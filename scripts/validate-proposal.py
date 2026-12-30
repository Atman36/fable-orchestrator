#!/usr/bin/env python3
"""Read-only proposal preconditions; not atomic application, approval or acceptance."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata


STATE_FIELDS = {"schema_version", "task_id", "attempt_id", "owner_id", "revision",
                "status", "allowed_next", "applied_proposals"}
PROPOSAL_FIELDS = {"schema_version", "proposal_id", "task_id", "attempt_id", "owner_id",
                   "expected_revision", "from_status", "to_status", "artifacts"}
DIGEST = re.compile(r"[0-9a-f]{64}\Z")


class Invalid(ValueError):
    pass


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, "proposal validation: invalid arguments\n")


def unique_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise Invalid("duplicate JSON key")
        value[key] = item
    return value


def reject_constant(value):
    raise Invalid("nonfinite JSON number")


def read_json(path, label):
    try:
        if not path.is_file():
            raise Invalid("JSON input must be a regular file")
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object,
                          parse_constant=reject_constant)
    except (OSError, UnicodeError, ValueError, RecursionError):
        raise Invalid(f"cannot read valid {label} JSON") from None


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def digest_string(value):
    return isinstance(value, str) and DIGEST.fullmatch(value) is not None


def envelope(value, fields, string_fields, label):
    if not isinstance(value, dict) or set(value) != fields:
        raise Invalid(f"invalid {label} fields")
    if type(value["schema_version"]) is not int or value["schema_version"] != 1:
        raise Invalid(f"invalid {label} schema version")
    if any(not nonempty(value[key]) for key in string_fields):
        raise Invalid(f"invalid {label} string field")


def canonical_path(value):
    return (isinstance(value, str) and bool(value) and "\\" not in value
            and not any(unicodedata.category(char) == "Cc" for char in value)
            and not any(part in {"", ".", ".."} for part in value.split("/")))


def validate_envelopes(state, proposal):
    envelope(state, STATE_FIELDS, ("task_id", "attempt_id", "owner_id", "revision", "status"), "state")
    envelope(proposal, PROPOSAL_FIELDS,
             ("proposal_id", "task_id", "attempt_id", "owner_id", "expected_revision",
              "from_status", "to_status"), "proposal")
    allowed = state["allowed_next"]
    if (not isinstance(allowed, list) or any(not nonempty(item) for item in allowed)
            or len(set(allowed)) != len(allowed)):
        raise Invalid("invalid allowed-next statuses")
    receipts = state["applied_proposals"]
    if (not isinstance(receipts, dict)
            or any(not nonempty(key) or not digest_string(value) for key, value in receipts.items())):
        raise Invalid("invalid applied-proposal receipts")
    artifacts = proposal["artifacts"]
    if not isinstance(artifacts, list) or not artifacts:
        raise Invalid("nonempty artifacts array required")
    paths = set()
    for artifact in artifacts:
        if not isinstance(artifact, dict) or set(artifact) != {"path", "sha256"}:
            raise Invalid("invalid artifact fields")
        path = artifact["path"]
        if not canonical_path(path) or not digest_string(artifact["sha256"]):
            raise Invalid("invalid artifact path or digest")
        if path in paths:
            raise Invalid("duplicate artifact path")
        paths.add(path)


def validate_artifacts(artifacts, artifact_root):
    try:
        root = artifact_root.resolve(strict=True)
        if not root.is_dir():
            raise Invalid("artifact root must be a directory")
        for artifact in artifacts:
            source = (root / artifact["path"]).resolve(strict=True)
            source.relative_to(root)
            if not source.is_file():
                raise Invalid("artifact must be a regular file")
            content = source.read_bytes()
            if not content:
                raise Invalid("artifact must be nonempty")
            if hashlib.sha256(content).hexdigest() != artifact["sha256"]:
                raise Invalid("artifact digest mismatch")
    except Invalid:
        raise
    except (OSError, UnicodeError, ValueError, RuntimeError):
        raise Invalid("artifact unavailable or outside root") from None


def validate(state, proposal, artifact_root):
    validate_envelopes(state, proposal)
    for key in ("task_id", "attempt_id", "owner_id"):
        if proposal[key] != state[key]:
            raise Invalid(f"{key} mismatch")
    canonical = json.dumps(proposal, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    proposal_sha256 = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    prior = state["applied_proposals"].get(proposal["proposal_id"])
    if prior is not None:
        if prior != proposal_sha256:
            raise Invalid("conflicting proposal ID reuse")
        decision = "already_applied"
    else:
        if proposal["expected_revision"] != state["revision"]:
            raise Invalid("stale proposal revision")
        if proposal["from_status"] != state["status"]:
            raise Invalid("from-status mismatch")
        if proposal["to_status"] not in state["allowed_next"]:
            raise Invalid("next status is not allowed")
        decision = "eligible"
    # Receipts suppress reapplication, never the current artifact-existence gate.
    validate_artifacts(proposal["artifacts"], artifact_root)
    return {"decision": decision, "proposal_sha256": proposal_sha256}


def main():
    parser = Parser(description=__doc__)
    parser.add_argument("--state", type=Path, required=True)
    parser.add_argument("--proposal", type=Path, required=True)
    parser.add_argument("--artifact-root", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = validate(read_json(args.state, "state"), read_json(args.proposal, "proposal"),
                          args.artifact_root)
    except (Invalid, OSError, UnicodeError, RecursionError) as exc:
        # Fixed diagnostics expose the failed guard, never input values or content.
        message = str(exc) if isinstance(exc, Invalid) else "invalid input"
        print(f"proposal validation: {message}", file=sys.stderr)
        return 1
    print(json.dumps(result, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
