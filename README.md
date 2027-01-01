# Gemini Chatbot with Memory

A command-line AI chatbot built with Python and the Gemini API. It remembers the conversation, even after you close the program, and it can act in different roles (personas) such as a Python tutor, a translator or an interview coach.

> **Branches**
> - `main`: the first basic chatbot. Each question is answered separately, with no memory.
> - `v2-file-memory` (this branch): chat memory saved to a file, personas, error handling, and a local setup with a secure API key.

## Features

- Continuous chat with Gemini
- Chat history saved to a JSON file and loaded again on the next run
- Personas with their own rules and their own history file
- Error handling, so a busy server does not crash the program
- API key stored in a `.env` file, never in the code

## How it works

1. `chatbot.py` loads the saved history from a JSON file (if it exists).
2. It creates a Gemini chat session that starts with that history, using the chosen persona as the system instruction.
3. `get_reply(message)` sends your message, saves both your message and the reply to the file, and returns the reply.
4. The loop at the bottom of the file reads your input and prints the reply.

## Project files

| File | Purpose |
|---|---|
| `chatbot.py` | Main chatbot code |
| `prompts.py` | Persona instructions (`PERSONAS` dictionary) |
| `prompt_test.py` | Runs a list of test inputs to compare replies after prompt changes |
| `requirements.txt` | Libraries needed |
| `.env.example` | Shows how to set your API key |
| `.gitignore` | Keeps `.env`, chat history and `venv` out of Git |

## Setup (Windows)

1. Install [Python 3](https://www.python.org/downloads/).
2. Create and activate a virtual environment:

   ```
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install the libraries:

   ```
   pip install -r requirements.txt
   ```

4. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).
5. Copy `.env.example` to a new file named `.env` and put your own key in it:

   ```
   GEMINI_API_KEY=your-key-here
   ```

## Run

```
python chatbot.py
```

Type your message at the `You:` prompt. Type `stop` to end the chat. Run it again and the bot continues from the saved history.

## Personas

Change the `PERSONA` value near the top of `chatbot.py` to switch behaviour:

| Persona | Behaviour |
|---|---|
| `tutor` | Explains Python in simple English with one example and a practice question |
| `translator` | Translates English to Japanese, with romaji and a short meaning |
| `interview_coach` | Asks one interview question at a time and gives short feedback |

Each persona keeps its own history file (`chat_history_<persona>.json`). To add a new persona, add an entry to `PERSONAS` in `prompts.py`.

## Prompt techniques used

- Clear role, rules and output format for each persona
- Rules that keep the bot in its role
- A small test script to compare replies after each prompt change

## Security

- Your API key lives only in `.env`, which is listed in `.gitignore`.
- Chat history files are also ignored by Git, because they contain private conversations.
- If a key is ever uploaded by mistake, delete it in Google AI Studio and create a new one.

## Future improvements

- Add a `clear` command to reset the saved history
- Limit how many past messages are sent to the model
- Stream replies word by word
- Support image and audio input
- Answer questions from uploaded documents (RAG)
- Build a web interface with a backend API
- Store chats in a database with user login
- Deploy the app online

## Built with

- Python
- [Google Gen AI SDK](https://pypi.org/project/google-genai/) (`google-genai`)
- `python-dotenv`
