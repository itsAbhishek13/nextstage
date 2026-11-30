# AI Diagnosis Engine (Phase 4)

## Flow
`NetworkCase -> Evidence Analyzer -> Rule Engine -> AI payload -> Anthropic provider -> Pydantic-validated AIDiagnosis`

## Answer-key isolation
`expected_fault` and `fix_steps` are deliberately excluded from `build_ai_payload()` and therefore never enter the AI prompt.

## Configuration
Set environment variables:

- `ANTHROPIC_API_KEY`
- `ANTHROPIC_MODEL` (optional, defaults to `claude-haiku-4-5`)

Do not commit API keys. Tests use fake providers and require no network or API credits.

## Safety behavior
The system prompt enforces evidence-before-inference and requires concise evidence-based reasoning rather than hidden chain-of-thought. Malformed model JSON raises `MalformedAIResponseError`; missing credentials raise `MissingAPIKeyError`.
