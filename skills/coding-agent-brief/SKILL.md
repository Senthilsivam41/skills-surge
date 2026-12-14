---
name: coding-agent-brief
description: Turns rough feature ideas, bug notes, PRDs, or specs into a structured, verifiable coding-agent prompt with runnable exit-code checks, Given/When/Then criteria, numeric eval gates, non-goals, test-first checkpoints, and stop conditions. Use when the user asks to write a prompt, brief, or task spec for an autonomous coding agent.
---

# Coding Agent Brief

Transforms unstructured brain-dumps, tickets, or specifications into a high-signal, copy-pasteable prompt for a coding agent. The goal is to make "done" something the agent can verify against exit codes, concrete assertions, and numeric thresholds rather than subjective judgment.

## Workflow

1. **Extract & Clarify Inputs:** Parse the user's rough notes or spec to identify the single core outcome, system context, target files, test/lint commands, and risk areas. If critical details are missing (e.g., sync vs. async, exact metric threshold, or test command), bake them into the `Stop and ask if:` section rather than guessing.
2. **Separate Standing Rules from Task Scope:** Keep repo-wide conventions (style guides, general CI mandates, preferred libraries) out of the prompt body. Mention at the end if any rules belong in `AGENTS.md` or `CLAUDE.md` instead.
3. **Prune Irrelevant Sections:** Only include criteria that apply to the task. Omit LLM/RAG eval bars for deterministic tasks; omit schema/migration warnings if no data layer is touched.
4. **Enforce Test-First for Non-Trivial Work:** Whenever logic, edge cases, or bug fixes are involved, include a checkpoint requiring failing tests and human sign-off before implementation.
5. **Output the Prompt:** Render the final brief inside a clean `text` or `markdown` code block using the exact skeleton below so the user can copy-paste it directly.

## Prompt Skeleton

```text
Task: <one outcome, one sentence>
Why: <the user/system problem; helps the agent make tradeoff calls>

Guardrails:
- <non-goals, off-limits files, public API preservation, no new dependencies>
- Do not edit existing tests to make them pass

Workflow:
- <For non-trivial tasks: write failing tests covering the acceptance criteria first, share the test output, and wait for approval before implementing>

Done looks like:
1. `<test cmd>` exits 0, including new tests for <specific cases>
2. `<eval cmd>` meets <metric> ≥ <threshold> on <frozen dataset> (include only for non-deterministic/LLM/RAG tasks)
3. Given <concrete input/state>, when <action>, then <observable result>
4. `<lint/typecheck cmd>` exits 0 with no new warnings

Report back:
- Raw command output for each verification check
- Short diff summary of changed files
- Explicit list of anything you could not verify

Stop and ask if:
- <specific ambiguity in requirements or existing repo patterns>
- Any check still fails after 3 attempts
- <unexpected schema, public API, or dependency change is required>
```

## Authoring Rules

- **Runnable checks over prose:** Replace vague goals ("works well", "fast", "clean") with exact CLI commands and exit codes (`pytest path/to/test.py` exits 0, `ruff check`, `mypy`, `npm test`).
- **Concrete Given/When/Then:** Always include realistic inputs, status codes, or payloads and the exact observable output or side effect.
- **Numeric thresholds for non-deterministic systems:** For LLM, RAG, or heuristic tasks, require a frozen golden dataset and an explicit numeric bar (e.g., `faithfulness >= 0.85`, `p95 latency < 200 ms`).
- **Explicit non-goals:** State what must *not* change (public signatures, unrelated modules, lockfiles, existing test assertions).
- **Defensive stop conditions:** Anticipate where an agent might hallucinate an assumption (e.g., sync vs. async primitives, retry/backoff conventions, migration safety) and instruct it to pause and ask.

## Post-Output Notes

After the prompt block, briefly add 2–3 bullet points explaining:
- Any sections intentionally omitted and why.
- Any ambiguities pushed into `Stop and ask if:` that the user could resolve upfront if they paste the target file.
- Any standing rules omitted from the brief that belong in `AGENTS.md` or `CLAUDE.md`.
