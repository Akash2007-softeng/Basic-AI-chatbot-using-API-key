# AI Chatbot with Memory (Python + Gemini API)

A command-line chatbot built with Python and Google's Gemini API. Version 2 remembers the conversation and keeps your API key out of the code.

## Features
- Chat with a Gemini model in the terminal
- Remembers earlier messages during the conversation
- API key stored in a `.env` file, not in the code
- Type `quit` to end the chat

## Tech Stack
- Python 3
- [google-genai](https://pypi.org/project/google-genai/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

## Project Structure
```
chatbot.py        # main chatbot code
.env.example      # template for your API key
requirements.txt  # required packages
.gitignore        # keeps .env and venv out of GitHub
README.md
```

## Setup

1. **Clone the repository**
   ```
   git clone https://github.com/Akash2007-softeng/Basic-AI-chatbot-using-API-key.git
   cd Basic-AI-chatbot-using-API-key
   ```

2. **Create and activate a virtual environment**
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
   On macOS or Linux, use `source venv/bin/activate` instead.

3. **Install the packages**
   ```
   pip install -r requirements.txt
   ```

4. **Add your API key**
   - Get a free key from [Google AI Studio](https://aistudio.google.com/apikey).
   - Copy `.env.example` and rename the copy to `.env`.
   - Open `.env` and replace the placeholder:
     ```
     GEMINI_API_KEY=your_api_key_here
     ```

5. **Run the chatbot**
   ```
   python chatbot.py
   ```

## Usage
```
You: hi
Bot: Hello! How can I help you today?
You: quit
```

## Output
![Chatbot output](output.png)

## Security
Never upload your `.env` file. It is listed in `.gitignore`. If your key is ever exposed, delete it in Google AI Studio and create a new one.

## Version History
- **v1:** basic chatbot with the API key entered at runtime
- **v2:** adds conversation memory and loads the API key from `.env`

## Future Improvements
- clearing the history with simple command
- limiting the history length
- personalising the chatbot
- Add error handling for invalid keys and network problems
- Save chat history to a file
- Build a web interface
