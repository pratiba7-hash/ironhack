# ai-content-creator

Project scaffold for a markdown-driven content creation pipeline.

## Structure
- `src/`: application code
- `knowledge_base/`: primary and secondary source material
- `templates/`: prompt templates
- `config/`: tooling configuration

## Pipeline
- `src/main.py` accepts an optional feature name and request text, then runs the prompt assembly pipeline.
- Run `python src/main.py --ui` to launch the Gradio UI after installing dependencies.
- The pipeline loads primary and secondary markdown knowledge base content, resolves feature-specific source groups from `config/sources.yaml`, and renders the matching prompt template from `templates/`.
- The assembled prompt includes the user request, the selected primary and secondary knowledge base content, and source references.
- Prompt settings and defaults live in `config/prompts.yaml`.
- Feature flags live in `config/features.yaml`.
- When `llm_generation` is enabled, the assembled prompt is sent through the LLM integration layer. If `OPENAI_API_KEY` is missing, the pipeline falls back to returning the composed prompt.
- Optional LLM settings come from environment variables such as `OPENAI_API_KEY`, `LLM_MODEL_NAME`, `LLM_TEMPERATURE`, and `OPENAI_API_BASE_URL`.
- Rendered prompts are appended to `logs/prompt_logs.jsonl` in JSONL format.
- A structured JSON copy of each prompt render is also stored in `logs/prompt_changes.json`.
