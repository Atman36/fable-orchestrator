#!/usr/bin/env python3
"""Offline tests for handoff snapshot validator."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.dont_write_bytecode = True
SCRIPT = Path(__file__).with_name("handoff-validate.py")
spec = importlib.util.spec_from_file_location("handoff_validate", SCRIPT)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        empty = Path(self.tmp.name) / "empty-git"
        empty.mkdir()
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_SYSTEM=os.devnull,
                   GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_COUNT="4",
                   GIT_CONFIG_KEY_0="core.hooksPath", GIT_CONFIG_VALUE_0=str(empty),
                   GIT_CONFIG_KEY_1="init.templateDir", GIT_CONFIG_VALUE_1=str(empty),
                   GIT_CONFIG_KEY_2="commit.gpgSign", GIT_CONFIG_VALUE_2="false",
                   GIT_CONFIG_KEY_3="tag.gpgSign", GIT_CONFIG_VALUE_3="false")
        isolated = patch.dict(os.environ, env, clear=True)
        isolated.start()
        self.addCleanup(isolated.stop)
        self.root = Path(self.tmp.name) / "repo"
        self.root.mkdir()
        for command in (["git", "init", "-q", str(self.root)],
                        ["git", "-C", str(self.root), "config", "user.email", "test@example.com"],
                        ["git", "-C", str(self.root), "config", "user.name", "test"]):
            subprocess.run(command, check=True, capture_output=True, timeout=10)
        (self.root / "x.txt").write_text("1\n")
        subprocess.run(["git", "-C", str(self.root), "add", "x.txt"], check=True, timeout=10)
        subprocess.run(["git", "-C", str(self.root), "commit", "-qm", "init"], check=True, timeout=10)
        self.branch = subprocess.check_output(["git", "-C", str(self.root), "branch", "--show-current"], text=True, timeout=10).strip()
        self.sha = subprocess.check_output(["git", "-C", str(self.root), "rev-parse", "HEAD"], text=True, timeout=10).strip()
        self.taskdir = Path(self.tmp.name) / "task"
        self.taskdir.mkdir()
        self.state = {
            "schema_version": 1, "handoff_id": "test-1", "generation": 1,
            "outgoing_head": "old", "next_task": "run test", "blockers": [],
            "checks": [], "workers": [],
            "git": {"repo_root": str(self.root), "branch": self.branch, "head_sha": self.sha,
                    "checked_at": "2026-10-26T08:00:00Z"}
        }
        (self.taskdir / "NEXT-SESSION.md").write_text("## Done\nnone\n## Remaining\nnext\n## Branch\nrepo\n## Next command\ngit status\n")
        self.write_state()
        self.ack()

    def write_json(self, name, data):
        (self.taskdir / name).write_text(json.dumps(data, indent=2) + "\n")

    def write_state(self):
        self.write_json("STATE.json", self.state)
        digest = hashlib.sha256((self.taskdir / "STATE.json").read_bytes()).hexdigest()
        self.release = {"status": "RELEASED", "handoff_id": self.state["handoff_id"],
                        "generation": self.state["generation"], "state_sha256": digest,
                        "next_sha256": hashlib.sha256((self.taskdir / "NEXT-SESSION.md").read_bytes()).hexdigest(),
                        "released_by": "old", "released_at": "2026-10-26T08:02:00Z"}
        self.write_json("RELEASE.json", self.release)

    def ack(self):
        self.write_json("ACK.json", {"status": "ACCEPTED", "handoff_id": self.state["handoff_id"],
                                   "generation": self.state["generation"],
                                   "state_sha256": self.release["state_sha256"],
                                   "next_sha256": self.release["next_sha256"],
                                   "accepted_by": "new", "accepted_at": "2026-10-26T08:03:00Z",
                                   "observed_branch": self.branch, "observed_head_sha": self.sha,
                                   "remaining_workers": []})

    def test_release_valid(self):
        self.assertIn("SNAPSHOT_VALIDATED", module.validate(self.taskdir, "release"))

    def test_ack_valid(self):
        self.assertIn("no proof", module.validate(self.taskdir, "ack"))

    def test_named_snapshot_types_are_bounded(self):
        for name in ("STATE.json", "RELEASE.json", "ACK.json", "NEXT-SESSION.md"):
            source = self.taskdir / name
            original = source.read_bytes()
            kinds = ["directory", "broken-symlink"]
            if hasattr(os, "mkfifo"):
                kinds.append("fifo")
            for kind in kinds:
                with self.subTest(name=name, kind=kind):
                    source.unlink()
                    try:
                        if kind == "directory":
                            source.mkdir()
                        elif kind == "fifo":
                            os.mkfifo(source)
                        else:
                            source.symlink_to(self.taskdir / "absent")
                        result = subprocess.run([sys.executable, "-B", str(SCRIPT),
                            str(self.taskdir), "--phase", "ack"], capture_output=True,
                            text=True, timeout=5)
                        self.assertEqual(result.returncode, 1)
                        self.assertEqual(result.stdout, "")
                        self.assertIn("must be a regular file", result.stderr)
                    finally:
                        if source.is_dir():
                            source.rmdir()
                        else:
                            source.unlink()
                        source.write_bytes(original)

    def test_regular_symlink_inputs_control(self):
        for name in ("STATE.json", "RELEASE.json", "ACK.json", "NEXT-SESSION.md"):
            source = self.taskdir / name
            regular = source.with_suffix(source.suffix + ".regular")
            source.rename(regular)
            source.symlink_to(regular)
        self.assertIn("SNAPSHOT_VALIDATED", module.validate(self.taskdir, "ack"))

    def test_second_state_hash_read_requires_regular_file(self):
        original_is_file = Path.is_file
        state_reads = 0

        def checked(source):
            nonlocal state_reads
            if source == self.taskdir / "STATE.json":
                state_reads += 1
                if state_reads == 2:
                    return False
            return original_is_file(source)

        with patch.object(Path, "is_file", checked), patch.object(
                Path, "read_bytes", side_effect=AssertionError("unexpected hash read")):
            with self.assertRaisesRegex(module.Invalid, "STATE.json must be a regular file"):
                module.validate(self.taskdir, "ack")
        self.assertEqual(state_reads, 2)

    def test_modified_state_blocks(self):
        self.state["next_task"] = "tampered"
        self.write_json("STATE.json", self.state)
        with self.assertRaisesRegex(module.Invalid, "sha256"):
            module.validate(self.taskdir, "ack")

    def test_wrong_ack_blocks(self):
        self.ack()
        a = json.loads((self.taskdir / "ACK.json").read_text())
        a["observed_head_sha"] = "0" * 40
        self.write_json("ACK.json", a)
        with self.assertRaisesRegex(module.Invalid, "observed Git"):
            module.validate(self.taskdir, "ack")

    def test_missing_release_blocks(self):
        (self.taskdir / "RELEASE.json").unlink()
        with self.assertRaisesRegex(module.Invalid, "RELEASE.json"):
            module.validate(self.taskdir, "release")

    def test_stale_head_blocks(self):
        (self.root / "x.txt").write_text("2\n")
        subprocess.run(["git", "-C", str(self.root), "commit", "-qam", "change"], check=True, timeout=10)
        with self.assertRaisesRegex(module.Invalid, "stale Git snapshot"):
            module.validate(self.taskdir, "release")

    def test_modified_next_session_blocks(self):
        (self.taskdir / "NEXT-SESSION.md").write_text("## Done\nnew\n## Remaining\nnext\n## Branch\nrepo\n## Next command\ngit status\n")
        with self.assertRaisesRegex(module.Invalid, "next_sha256"):
            module.validate(self.taskdir, "release")

    def test_incomplete_next_session_blocks(self):
        (self.taskdir / "NEXT-SESSION.md").write_text("## Done\n")
        with self.assertRaisesRegex(module.Invalid, "missing ## Remaining"):
            module.validate(self.taskdir, "release")

    def test_invalid_generation_blocks(self):
        self.state["generation"] = True
        self.write_state()
        with self.assertRaisesRegex(module.Invalid, "generation"):
            module.validate(self.taskdir, "release")


if __name__ == "__main__":
    unittest.main()
