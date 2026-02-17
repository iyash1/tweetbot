# 🕊️ Tweet Bot (OpenAI SDK + Agents)

A small agent-based tweet generator that uses the `openai-agents` package to produce an informative, engaging tweet for a given topic.

## What this does

`app.py` creates an Agent with simple instructions to generate a tweet (under 280 characters) and runs it via `Runner.run` using the provided topic. The script prints the agent's final output to the console.

## Requirements

* Python 3.12+
* OpenAI Agents SDK
* dotenv (for environment variable management)
* asyncio (for async execution)

## Setup

1. Create and activate a virtual environment (optional but recommended):

```bash
conda create -n factchecker python=3.12
```
Activate it:
```bash
conda activate factchecker
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Provide your OpenAI API key. Create a `.env` file in the project root with:

```text
OPENAI_API_KEY=your_api_key_here
```

The project uses `python-dotenv`, so `app.py` will load that `.env` file automatically.

Alternatively you can export the variable in your shell instead of using a `.env` file:

```bash
export OPENAI_API_KEY="your_api_key_here"
```

## Usage

Run the script and pass a topic to generate a tweet for:

```bash
python app.py --topic "Your topic here"
```

Example:

```bash
python app.py --topic "climate change adaptation"
```

If you omit `--topic`, the script will raise an error indicating a topic is required.

## Expected output

When successful, the script prints a short header, then the agent's response. The key printed value is the agent's `final_output` which contains the generated tweet (should include at least one emoji and a hashtag).

Example console snippet (truncated):

```
✅ Agent 'Tweet Bot' created successfully!
🔍 Asking the Tweet Bot to generate a tweet for: 'climate change adaptation'

--- 🤖 AGENT'S RESPONSE ---

<tweet text here>

--- 🤖 END OF AGENT'S RESPONSE ---
```

## Troubleshooting

- `OPENAI_API_KEY not found`: Ensure `.env` exists or the variable is exported in your shell.
- Dependency errors: check that you're using a compatible Python version and that `pip install -r requirements.txt` completed successfully.
- Network / API errors: confirm your OpenAI API key is valid and that you have network access.

## Files of interest

- `app.py` — main script that builds the agent and runs it.
- `requirements.txt` — Python dependencies to install.

