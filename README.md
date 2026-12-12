# Basic AI Chatbot (Python + Gemini API)
A simple text chatbot built in Google Colab using Python and Google's Gemini API.
## Features
- Chat with the Gemini model in a loop
- Remembers earlier messages during the same session
- API key is entered through a hidden prompt and is not written in the code
- Type `quit` to end the chat
## Tech Stack
- Python 3
- Google Colab
- [google-genai](https://pypi.org/project/google-genai/) library
- Model: `gemini-3.8-flash`
## Getting an API Key
1. Open [Google AI Studio](https://aistudio.google.com/apikey).
2. Sign in and create an API key.
3. Keep it private. Never commit it to GitHub.
## How to Run
1. Open [Google Colab](https://colab.research.google.com).
2. Click **File > Open notebook > Upload** and select `AI_Chatbot.ipynb`.
3. Click **Runtime > Run all**.
4. Paste your API key when asked, then start chatting. Type `quit` to stop.
## Output
![Chatbot output](output1.png)(output2.png)

## Future Improvements
- Add error handling for invalid keys and network problems
- Build a web interface
- Save chat history to a file
