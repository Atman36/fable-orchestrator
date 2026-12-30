#!/usr/bin/env python3
"""Isolated subprocess regressions for the read-only proposal precondition check."""

import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


HELPER = Path(__file__).resolve().with_name("validate-proposal.py")


def canonical_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=True).encode("utf-8")).hexdigest()


def tree_snapshot(root):
    result = {}
    for path in root.rglob("*"):
        key = str(path.relative_to(root))
        if path.is_symlink():
            result[key] = ("symlink", str(path.readlink()))
        elif path.is_file():
            result[key] = ("file", hashlib.sha256(path.read_bytes()).hexdigest())
        else:
            result[key] = ("other",)
    return result


class ProposalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "task"
        self.root.mkdir()
        self.inputs = self.base / "inputs"
        self.inputs.mkdir()
        self.decoy = self.base / "unrelated-cwd"
        self.decoy.mkdir()
        (self.decoy / "report.md").write_text("decoy-private-marker\n", encoding="utf-8")
        self.report = self.root / "reports" / "worker.md"
        self.report.parent.mkdir()
        self.report.write_text("bounded report\n", encoding="utf-8")
        self.state_path = self.inputs / "state.json"
        self.proposal_path = self.inputs / "proposal.json"
        self.state = {
            "schema_version": 1, "task_id": "T1", "attempt_id": "attempt-1",
            "owner_id": "worker-1", "revision": "revision-1", "status": "in-progress",
            "allowed_next": ["verify"], "applied_proposals": {},
        }
        self.proposal = {
            "schema_version": 1, "proposal_id": "proposal-Ω", "task_id": "T1",
            "attempt_id": "attempt-1", "owner_id": "worker-1",
            "expected_revision": "revision-1", "from_status": "in-progress",
            "to_status": "verify",
            "artifacts": [{"path": "reports/worker.md",
                           "sha256": hashlib.sha256(self.report.read_bytes()).hexdigest()}],
        }

    def invoke(self, state=None, proposal=None, raw_state=None, raw_proposal=None,
               root=None, args=None):
        self.state_path.write_bytes(raw_state if raw_state is not None else
                                    json.dumps(self.state if state is None else state).encode("utf-8"))
        self.proposal_path.write_bytes(raw_proposal if raw_proposal is not None else
                                       json.dumps(self.proposal if proposal is None else proposal).encode("utf-8"))
        before = tree_snapshot(self.base)
        command = [sys.executable, "-B", str(HELPER)]
        command.extend(args if args is not None else [
            "--state", str(self.state_path), "--proposal", str(self.proposal_path),
            "--artifact-root", str(self.root if root is None else root),
        ])
        result = subprocess.run(command, capture_output=True, timeout=5, cwd=self.decoy)
        self.assertEqual(tree_snapshot(self.base), before, "checker changed input/artifact/decoy files")
        return result

    def assert_decision(self, result, decision, proposal=None):
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = {"decision": decision, "proposal_sha256": canonical_digest(
            self.proposal if proposal is None else proposal)}
        self.assertEqual(result.stdout, json.dumps(expected, separators=(",", ":")).encode() + b"\n")
        self.assertEqual(result.stderr, b"")

    def assert_rejected(self, result):
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b"")
        self.assertTrue(result.stderr.startswith(b"proposal validation: "), result.stderr)
        self.assertLess(len(result.stderr), 256)
        self.assertNotIn(b"private-marker", result.stderr)
        self.assertNotIn(str(self.base).encode(), result.stderr)

    def test_eligible_from_explicit_root_with_unrelated_decoy_cwd(self):
        self.assert_decision(self.invoke(), "eligible")

    def test_coordinator_supplies_transition_names(self):
        self.state["status"] = "custom-current"
        self.state["allowed_next"] = ["custom-next"]
        self.proposal["from_status"] = "custom-current"
        self.proposal["to_status"] = "custom-next"
        self.assert_decision(self.invoke(), "eligible")

    def test_missing_unknown_and_invalid_schema(self):
        for target in ["state", "proposal"]:
            original = getattr(self, target)
            cases = [None, [], {}, dict(original, extra="private-marker")]
            for version in [True, False, None, "1", 1.0, 0, 2]:
                cases.append(dict(original, schema_version=version))
            for value in cases:
                with self.subTest(target=target, value=value):
                    raw = json.dumps(value).encode()
                    self.assert_rejected(self.invoke(**{"raw_" + target: raw}))

    def test_every_required_field_and_nonempty_string(self):
        string_keys = {
            "state": ["task_id", "attempt_id", "owner_id", "revision", "status"],
            "proposal": ["proposal_id", "task_id", "attempt_id", "owner_id",
                         "expected_revision", "from_status", "to_status"],
        }
        for target in ["state", "proposal"]:
            original = getattr(self, target)
            for key in original:
                value = copy.deepcopy(original)
                del value[key]
                with self.subTest(target=target, missing=key):
                    self.assert_rejected(self.invoke(**{target: value}))
            for key in string_keys[target]:
                for invalid in [None, True, 7, "", " \t"]:
                    value = dict(original, **{key: invalid})
                    with self.subTest(target=target, key=key, invalid=invalid):
                        self.assert_rejected(self.invoke(**{target: value}))

    def test_allowed_next_and_receipt_shapes(self):
        for allowed in [None, {}, "verify", ["verify", "verify"], [""], [" "], [True], [7]]:
            with self.subTest(allowed=allowed):
                self.assert_rejected(self.invoke(state=dict(self.state, allowed_next=allowed)))
        for receipts in [None, [], "receipt", {"": "a" * 64}, {" ": "a" * 64},
                         {"p": "A" * 64}, {"p": "a" * 63}, {"p": 1}, {"p": "g" * 64}]:
            with self.subTest(receipts=receipts):
                self.assert_rejected(self.invoke(state=dict(self.state, applied_proposals=receipts)))

    def test_artifact_envelope_and_distinct_paths(self):
        item = self.proposal["artifacts"][0]
        cases = [None, [], {}, [None], [dict(item, extra=True)], [{"path": item["path"]}],
                 [{"sha256": item["sha256"]}], [item, item]]
        cases.extend([dict(item, sha256=digest)] for digest in [None, True, "A" * 64, "a" * 63, "g" * 64])
        for artifacts in cases:
            with self.subTest(artifacts=artifacts):
                self.assert_rejected(self.invoke(proposal=dict(self.proposal, artifacts=artifacts)))

    def test_exact_identities_checked_before_duplicate_lookup(self):
        self.state["applied_proposals"] = {self.proposal["proposal_id"]: canonical_digest(self.proposal)}
        self.state["revision"] = "revision-2"
        for key in ["task_id", "attempt_id", "owner_id"]:
            for replacement in ["other", " " + self.proposal[key]]:
                changed = dict(self.state, **{key: replacement})
                with self.subTest(key=key, replacement=replacement):
                    self.assert_rejected(self.invoke(state=changed))

    def test_wrong_task_attempt_owner_without_receipt(self):
        for key in ["task_id", "attempt_id", "owner_id"]:
            with self.subTest(key=key):
                self.assert_rejected(self.invoke(proposal=dict(self.proposal, **{key: "other"})))

    def test_stale_revision_is_inert(self):
        self.assert_decision(self.invoke(), "eligible")
        self.assert_rejected(self.invoke(proposal=dict(self.proposal, expected_revision="revision-old")))

    def test_wrong_from_status_and_disallowed_next_are_inert(self):
        self.assert_rejected(self.invoke(proposal=dict(self.proposal, from_status="todo")))
        self.assert_rejected(self.invoke(proposal=dict(self.proposal, to_status="done")))
        self.assert_rejected(self.invoke(state=dict(self.state, allowed_next=[])))

    def test_missing_empty_and_changed_hash_artifacts(self):
        self.assert_decision(self.invoke(), "eligible")
        self.report.unlink()
        self.assert_rejected(self.invoke())
        self.report.write_bytes(b"")
        self.assert_rejected(self.invoke())
        self.report.write_text("changed-private-marker\n", encoding="utf-8")
        self.assert_rejected(self.invoke())

    def test_artifact_integrity_is_checked(self):
        self.assert_decision(self.invoke(), "eligible")
        self.proposal["artifacts"][0]["sha256"] = "0" * 64
        self.assert_rejected(self.invoke())

    def test_noncanonical_paths_are_rejected(self):
        paths = [None, 1, True, "", "/reports/worker.md", str(self.report), "../outside",
                 "./reports/worker.md", "reports/../reports/worker.md", "reports//worker.md",
                 "reports/worker.md/", "reports\\worker.md", "a\x00b", "a\nb", "a\tb", "a\x7fb"]
        for path in paths:
            proposal = copy.deepcopy(self.proposal)
            proposal["artifacts"][0]["path"] = path
            with self.subTest(path=path):
                self.assert_rejected(self.invoke(proposal=proposal))

    def test_symlink_escape_rejected_and_inside_alias_accepted(self):
        outside = self.base / "outside.md"
        outside.write_bytes(self.report.read_bytes())
        (self.root / "escape").symlink_to(outside)
        (self.root / "escape-dir").symlink_to(self.base, target_is_directory=True)
        for path in ["escape", "escape-dir/outside.md"]:
            proposal = copy.deepcopy(self.proposal)
            proposal["artifacts"][0]["path"] = path
            self.assert_rejected(self.invoke(proposal=proposal))
        (self.root / "alias").symlink_to(self.report)
        self.proposal["artifacts"][0]["path"] = "alias"
        self.assert_decision(self.invoke(), "eligible")

    def test_invalid_roots_and_nonregular_artifacts(self):
        for root in [self.base / "missing-root", self.report]:
            self.assert_rejected(self.invoke(root=root))
        (self.root / "directory").mkdir()
        (self.root / "broken").symlink_to(self.base / "missing")
        (self.root / "loop").symlink_to("loop")
        os.mkfifo(self.root / "fifo")
        for path in ["directory", "broken", "loop", "fifo"]:
            proposal = copy.deepcopy(self.proposal)
            proposal["artifacts"][0]["path"] = path
            with self.subTest(path=path):
                self.assert_rejected(self.invoke(proposal=proposal))

    def test_invalid_duplicate_and_nonfinite_json(self):
        for target in ["state", "proposal"]:
            valid = json.dumps(getattr(self, target)).encode()
            duplicate = valid[:-1] + b',"schema_version":1}'
            nested_duplicate = valid.replace(b'"schema_version": 1', b'"schema_version": {"x":1,"x":2}')
            for raw in [b"", b"[", b"\xff", b"{} trailing", duplicate, nested_duplicate,
                        valid.replace(b'"schema_version": 1', b'"schema_version": NaN')]:
                with self.subTest(target=target, raw=raw):
                    self.assert_rejected(self.invoke(**{"raw_" + target: raw}))

    def test_canonical_duplicate_after_lost_notification_and_advanced_revision(self):
        digest = canonical_digest(self.proposal)
        # A durable receipt and advanced coordinator state survive; no notification exists.
        self.state.update(revision="revision-2", status="verify", allowed_next=[],
                          applied_proposals={self.proposal["proposal_id"]: digest})
        reordered = dict(reversed(list(self.proposal.items())))
        self.assert_decision(self.invoke(proposal=reordered), "already_applied")
        self.assert_decision(self.invoke(raw_proposal=json.dumps(reordered, ensure_ascii=False,
                                                               indent=4).encode()), "already_applied")
        self.assertEqual(json.loads(self.state_path.read_text()), self.state)

    def test_conflicting_duplicate_id_rejected(self):
        self.state["applied_proposals"] = {self.proposal["proposal_id"]: "0" * 64}
        self.assert_rejected(self.invoke())

    def test_crash_before_receipt_does_not_self_declare_applied(self):
        self.assert_decision(self.invoke(), "eligible")
        self.state.update(revision="revision-2", status="verify")
        self.assert_rejected(self.invoke())
        self.assertEqual(json.loads(self.state_path.read_text())["applied_proposals"], {})

    def test_duplicate_cannot_release_later_attempt(self):
        self.state.update(attempt_id="attempt-2", owner_id="worker-2", revision="revision-2",
                          applied_proposals={self.proposal["proposal_id"]: canonical_digest(self.proposal)})
        self.assert_rejected(self.invoke())

    def test_successful_process_exit_cannot_replace_missing_report(self):
        completed = subprocess.run([sys.executable, "-B", "-c", "pass"], cwd=self.decoy,
                                   capture_output=True, timeout=5)
        self.assertEqual(completed.returncode, 0)
        self.report.unlink()
        self.assert_rejected(self.invoke())
        self.state["applied_proposals"] = {self.proposal["proposal_id"]: canonical_digest(self.proposal)}
        self.assert_rejected(self.invoke())

    def test_malformed_duplicate_still_rejected_before_receipt(self):
        self.state["applied_proposals"] = {self.proposal["proposal_id"]: canonical_digest(self.proposal)}
        self.assert_rejected(self.invoke(proposal=dict(self.proposal, unexpected=True)))
        self.assert_rejected(self.invoke(state=dict(self.state, unexpected=True)))

    @unittest.skipUnless(hasattr(os, "mkfifo"), "FIFO unavailable")
    def test_nonregular_json_input_is_rejected_without_waiting(self):
        fifo = self.base / "input.fifo"
        os.mkfifo(fifo)
        for state, proposal in [(fifo, self.proposal_path), (self.state_path, fifo)]:
            self.assert_rejected(self.invoke(args=["--state", str(state),
                "--proposal", str(proposal), "--artifact-root", str(self.root)]))

    def test_missing_inputs_and_invalid_arguments_are_bounded(self):
        cases = [[], ["--private-marker"],
                 ["--state", str(self.base / "missing-private-marker"), "--proposal", str(self.proposal_path),
                  "--artifact-root", str(self.root)],
                 ["--state", str(self.inputs), "--proposal", str(self.proposal_path),
                  "--artifact-root", str(self.root)]]
        for args in cases:
            with self.subTest(args=args):
                self.assert_rejected(self.invoke(args=args))


if __name__ == "__main__":
    unittest.main(verbosity=2)
