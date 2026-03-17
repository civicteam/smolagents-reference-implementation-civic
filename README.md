# Smolagents + Civic MCP Hub

Reference implementation for connecting [Smolagents](https://huggingface.co/docs/smolagents) (HuggingFace) to [Civic's MCP Hub](https://docs.civic.com/civic/recipes/smolagents).

## Prerequisites

- Python 3.10+
- A Civic account with a token from [nexus.civic.com](https://nexus.civic.com)
- An Anthropic API key (used via LiteLLM)

## Setup

```bash
cp .env.example .env
# Edit .env with your CIVIC_TOKEN and ANTHROPIC_API_KEY

pip install -e .
```

## Usage

**Run the CLI demo:**

```bash
python main.py
```

**Run the web chat UI:**

```bash
uvicorn chat:app --reload
# Open http://localhost:8000
```

## Key Notes

- Transport must be `"streamable-http"` (hyphen, not underscore) when configuring `MCPClient`.
- Use `LiteLLMModel` with `model_id="anthropic/claude-sonnet-4-6"` — not `OpenAIServerModel`.
- Install with `smolagents[mcp]` to include MCP client support.

## Full Docs

https://docs.civic.com/civic/recipes/smolagents
