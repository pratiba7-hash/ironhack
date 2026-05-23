# Codex Instructions

## Project Focus
This project ingests markdown files, manages knowledge bases, stores prompt templates, integrates with an LLM, and runs an end-to-end content pipeline.

## Allowed Scope
- Work only inside `src/`, `templates/`, `config/`, and related documentation files.
- Keep markdown ingestion, knowledge base handling, prompt templates, and LLM integration aligned with the project scope.

## Required Behavior
- Check `PROJECT_REQUIREMENTS.md` before making changes.
- Prefer small, reviewable edits.
- Keep prompts centralized in `templates/`.
- Keep configuration in `config/`.
- Keep source code in `src/`.

## Not Allowed
- Do not change scope without updating `PROJECT_REQUIREMENTS.md`.
- Do not hard-code secrets.
- Do not make destructive changes.
- Do not move files out of the approved structure without approval.
- Do not comit .gitignore and .env files to repo

## Review Rules
- Update docs when behavior changes.
- Keep changes modular and easy to test.
- Verify markdown ingestion and prompt-template flow after edits.
