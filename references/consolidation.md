# Consolidation — promoting feedback into rules

Read this file when the review trigger fires (see
`references/feedback-loop.md` § Review trigger) and the user confirms a
consolidation run.

Consolidation is a normal task through the pipeline: spec → executor → fresh
verifier, target repo = this skill's directory.

**Exception for the skill's own files:** subagent edits to the startup-loaded
SKILL.md get blocked by the self-modification classifier when the text arrives
via a spec file — the head applies SKILL.md/CHANGELOG edits itself in the main
session, grounded in the user's in-conversation instruction; the fresh
verifier still validates the result.

- **Journal preflight:** run `python3 scripts/feedback-log.py audit` before
  counting. Malformed records or exact duplicates block consolidation;
  provenance warnings require investigation. Exact duplicates count once.
  In a multi-installation review, audit each active journal separately. A
  failed journal blocks its own consolidation: quarantine it from promotion
  counts and dispositions, while separately valid journals may still be
  reviewed. For comparison only, match canonical record fields (including
  originating session when present), ignoring archive disposition and archive
  metadata. Do not equate records by issue key alone. Cross-check active
  records against historical copies and archives: a copy or previously archived
  incident adds no new vote. Hold ambiguous matches for provenance review;
  do not rewrite source records or invent session IDs.
- **Promotion gate:** promote a cluster only at ≥2 observations from ≥2
  sessions; a single anecdote is promoted only on explicit user request.
  Count distinct originating `session_id` values, not tasks, workers, dates,
  or copies of the same journal. Legacy entries without IDs need independent
  originating-session evidence; do not backfill guessed provenance. A
  correction, refutation, or retry of one incident is not a new occurrence.
- **Smallest surface wins:** routing lesson → routing-table row; spec-quality
  lesson → spec template or readiness test; verification lesson → DoD/verifier
  rules; scope lesson → Boundaries defaults; project-specific trap → that
  project's CLAUDE.md or dossier, never this skill. Situational reference
  material (needed only when a specific situation arises) → the matching
  `references/*.md`, with an imperative pointer at the decision point in
  SKILL.md. Spec/DoD trap lessons (secondhand-claim surfaces,
  category-enumeration corollaries, DoD-gate rules) append to
  `references/spec-traps.md`, not to SKILL.md — that keeps the always-loaded
  file's weight flat.
- **Prune before adding:** for every candidate, locate the current covering
  clause first. Then audit the destination section for duplicate, superseded,
  dated, or overly situational guidance; delete it or move it to the narrowest
  reference before adding new text. A consolidation that only appends while an
  equivalent rule already exists is incomplete. Disposition already-covered
  observations now; do not leave them pending for another wording pass.
- **Check behavioral changes before promotion:** for feedback-derived behavior
  changes, propose a minimal bounded edit. Copy edits, explicit owner policy
  changes and routine execution do not need this comparison. Use local masked
  or synthetic cases: prior failures plus independent cases covering the target and
  previously working behavior. Keep independent cases out of drafting, and use
  fresh independent cases after tuning. Keep expected answers and private
  evidence out of drafting. While generating answers, hide expected results
  and private evidence as required by `references/spec-traps.md`'s evaluation
  principle.

  Freeze the checks for each case. Compare baseline and proposed revision on
  exactly the same cases, settings and repeat counts. Run nondeterministic
  cases at least twice. Record per-case outcomes in the existing local report. Aggregates must
  not hide regressions or absent, unverified or inconsistent comparisons.

  A new or revised behavioral rule needs a reproducible gain on an independent
  target and no new failures. Retirement needs gates to keep passing without
  the rule on original failure artifacts and a representative independent
  control.
  Equality suffices for retirement. Reject missing or mixed evidence and new
  behavior without gain using `rejected(<reason>)` with a short reason. Consult
  previous rejections before retrying an equivalent proposal and require
  changed evidence.

  Treat model-, harness-, and tool-specific guidance as versioned. If a rule
  fails again in another session, the next consolidation promotes the repeated
  operation into a script, executable check, capability boundary, or typed
  state transition instead of restating prose. Record an explicit limitation
  when no deterministic enforcement is possible.
- **Count with a parser:** counts over `log.jsonl` come from a JSON parser
  (`python3 -c "..."`), never a grep for an exact `"key":"value"` string —
  JSON formatting varies across writers and a grep silently undercounts.
  Preflight the chosen parser with `command -v`; use `python3` as the standard
  fallback instead of piping into an unverified optional binary.
- **Privacy scrub:** generalized wording only; no project names, private
  paths, client or employer specifics in tracked files.
- **Disposition:** every reviewed entry becomes `applied@<version>` or
  `rejected(<reason>)`; move them only through
  `python3 scripts/feedback-log.py archive --dispositions <json>` (a list of
  `{"record", "disposition"}`; locked and fingerprint-matched. All dispositions
  are validated before writes; archive append and journal rewrite are separate
  operations, so an interrupted move may need recovery).
  Events appended after the snapshot stay pending. Never rewrite the journal
  from a read snapshot. Bump CHANGELOG.md; regenerate SUMMARY.md.
- **Measure and audit the edit:** size deltas are in bytes (`wc -c`), never
  lines — a reflow makes line counts incomparable across versions; and any
  compression or rewrite of a rules section gets a clause-level diff audit by
  the fresh verifier, because even careful rewriting silently drops directives.
- **Recompute every number:** the fresh verifier recomputes each numeric claim
  in the new CHANGELOG entry (records, sessions, dispositions, per-rule
  session counts) with a JSON parser over the journals and the disposition
  file; a count taken from the semantic cluster instead of the applied records
  is a finding. Session counts follow the provenance rule above: records
  without `session_id` are unknown, so claim "at least N".
- **DoD:** `scripts/feedback-log.py audit` and `scripts/publish-check.sh` exit 0; hard rules unchanged unless the
  user approved changing them; frontmatter intact. Commit; push on user
  confirmation or when the user asked for publication.
