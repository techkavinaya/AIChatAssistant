# AI Chat Assistant

An AI-powered chat application built using Python, Flask, HTML, CSS, JavaScript, and the Google Gemini API.

## Features

- AI-powered chat responses
- Conversation history
- Custom instructions
- Clear chat functionality
- Error handling
- Secure API key using environment variables
- Simple and user-friendly interface

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Google Gemini API
- python-dotenv

## Project Structure

AIChatAssistant/
│
├── app.py
├── requirements.txt
├── .gitignore
├── .env
│
└── templates/
    └── index.html

## How to Run

1. Create and activate a Python virtual environment.
2. Install the required packages:

   pip install -r requirements.txt

3. Add your Gemini API key to the `.env` file:

   GEMINI_API_KEY=your_api_key_here

4. Run the application:

   python app.py

5. Open the local URL shown in the terminal.

## Security

The API key is stored in the `.env` file and is excluded from GitHub using `.gitignore`.