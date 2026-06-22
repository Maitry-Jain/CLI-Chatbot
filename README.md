# Gemini CLI Chatbot

A simple Command Line Interface (CLI) chatbot built using Python and the Google Gemini API. This project allows users to interact with Google's Gemini model directly from the terminal while maintaining conversation history during a session.

## Features

- Chat with Gemini AI from the terminal
- Uses Google AI Studio API key
- Conversation memory within a session
- Environment variable support for secure API key storage
- Simple and beginner-friendly project structure
- Easy to extend with additional features

## Tech Stack

- Python 3.x
- Google Gemini API
- python-dotenv
- VS Code

## Project Structure
chatbot/
│
├── chatbot.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md

## Prerequisites

Before running this project, make sure you have:

- Python 3.10 or higher
- A Google AI Studio API key
- VS Code (recommended)

## Installation

1. Clone the Repository

```bash
git clone https://github.com/Maitry-Jain/CLI-Chatbot.git
cd CLI-Chatbot
2.Create a Virtual Environment
python -m venv venv
venv\Scripts\activate
3.Install Dependencies
pip install -r requirements.txt
4.Create a .env file
GEMINI_API_KEY=your_api_key_here
5.Running the Chatbot
python chatbot.py
