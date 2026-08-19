# AI Technical Tutor — Examples

This folder contains small example scripts showing how to call LLMs for a tutoring-style application. They are minimal, educational examples meant for experimentation and adaptation.

## Contents

- `openai_ai_tutor.py` — Example using OpenAI API to build a simple tutor-style interaction. Look for API key usage and request/response code inside the file.
- `ollama_tutor.py` — Example demonstrating a local Ollama/LLM host integration for tutor-style prompts. Check for endpoint and port configuration in the script.

## Prerequisites

- Python 3.8+.
- Install dependencies required by the scripts. Typical packages include `openai`, `requests`, or other HTTP/LLM client libraries.

Example setup (adjust packages to match the scripts' imports):

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install --upgrade pip
pip install openai requests
```

## Environment variables and configuration

- For `openai_ai_tutor.py`: set `OPENAI_API_KEY` in your environment (or adapt the script to read from a `.env`).
- For `ollama_tutor.py`: ensure any Ollama/local LLM endpoint or socket is running and configured; set the endpoint URL or port if the script expects it.

## Running

- Run the OpenAI tutor example:

```bash
python openai_ai_tutor.py
```

- Run the Ollama/local tutor example:

```bash
python ollama_tutor.py
```

Inspect the scripts for required arguments, prompt inputs, and optional flags.

## Notes

- These scripts are designed for learning and prototyping; add error handling, rate-limit/backoff logic, and secrets management before using them in production.
- If a script uses synchronous HTTP calls, consider adding async support or batching for better performance.

## Suggested next steps

- Add a `requirements.txt` with exact dependencies.
- Add `.env.example` showing required environment variables like `OPENAI_API_KEY` and any Ollama host settings.
- Add small example inputs or tests that demonstrate a complete tutor session.

---

Want me to generate a `requirements.txt`, add `.env.example`, or annotate the scripts with brief inline comments? Reply which one you want next.
