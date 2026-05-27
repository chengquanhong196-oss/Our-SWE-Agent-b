# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Run tests
d:/SWE_Agent/.venv/Scripts/python.exe -m pytest d:/SWE_Agent/MyOwnAgent/tests/ -v

# Run the agent (requires API key)
cd d:/SWE_Agent/MyOwnAgent
export DEEPSEEK_API_KEY="sk-xxx"
PYTHONPATH="d:/SWE_Agent/MyOwnAgent/src" \
  d:/SWE_Agent/.venv/Scripts/python.exe \
  -m minisweagent.run.cli "task description" -m deepseek/deepseek-chat
```

The venv is at `d:/SWE_Agent/.venv`. Source code lives under `src/minisweagent/`. The `PYTHONPATH` must point to `src/` — there is no `setup.py` or `pyproject.toml`.

## Architecture

Three-layer decoupled architecture with abstract base classes at each boundary:

**Agent layer** (`agents/`) — State machine in `default.py` driving the `MODEL → PARSE → EXECUTE → OBSERVE` loop. Terminal states: `SUBMITTED`, `LIMIT_STEP`, `LIMIT_COST`, `ERROR`. The agent owns message history and delegates model calls and command execution to the layers below.

**Model layer** (`models/`) — `litellm_model.py` wraps litellm for LLM calls. Its critical job is `_strict_parse_actions()` which enforces the single-action protocol: exactly 1 command per turn, no mixing tool-calls with text blocks. Returns `FormatError` (not raised as exception to the agent loop) when 0 or >1 actions are parsed.

**Environment layer** (`environments/`) — `local.py` runs shell commands via `subprocess.run(shell=True)`. Truncates output >10K chars (keeps first 5K + last 5K).

## Key design rules

- **Single action protocol**: Every model response must contain exactly 1 executable command. Formats: ` ```mswea_bash_command ... ``` ` or `<mswea_bash_command>...</mswea_bash_command>`. Tool-calls with function name `bash` or `mswea_bash_command` are also recognized. Mixing triggers `FormatError`.
- **Submission gate**: The agent only accepts `COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT` when `returncode == 0`. Non-zero returncode with submission marker = rejection and retry.
- **Cost tracking**: litellm's `cost_calculator.completion_cost()` is called but may return 0 for some providers — cost limit enforcement is unreliable for non-OpenAI models.
- **Tests use mocks**: Agent tests use `DummyMockModel` and `DummyMockEnvironment` from `test_agent.py` — no real LLM or shell execution in tests.

## Spec-driven development

This project uses the speckit (SDD) methodology. Specs live in `specs/001-agent-core/` (spec.md, plan.md, tasks.md). The constitution at `.specify/memory/constitution.md` defines the five core principles that govern all code changes.
