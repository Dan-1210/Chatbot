## AETHER – Your Intelligent Workspace

### A Full-Stack Generative AI-Powered Conversational Assistant

AETHER is an intelligent conversational assistant powered by Generative AI and Large Language Models (LLMs). It is designed to provide natural, meaningful, and context-aware responses through an interactive chat interface.

Unlike traditional rule-based chatbots that depend on predefined responses, AETHER uses a Generative AI model to understand user inputs and generate responses dynamically.

## About the Project

AETHER demonstrates the practical application of Generative AI in conversational systems. It integrates the Gemini API to process user messages and generate human-like responses.

The assistant supports ongoing conversations, maintains conversational context, and allows users to interact naturally through multiple chat sessions.

## Key Features

- **Generative AI Response Generation:** Generates dynamic responses using a Large Language Model.
- **Context-Aware Conversations:** Uses previous conversational context to provide relevant follow-up responses.
- **Conversational Memory:** Maintains conversation information across interactions.
- **Multiple Chat Sessions:** Allows users to create and manage separate conversations.
- **Response Regeneration:** Allows users to generate an alternative response.
- **Conversation History:** Stores and retrieves previous conversations.
- **Interactive Chat Interface:** Provides a user-friendly conversational experience.

## How AETHER Works

1. The user enters a message through the chat interface.
2. The message is sent to the backend for processing.
3. The Generative AI service forwards the input to the Gemini model.
4. The model processes the input and generates a response.
5. Conversational context is maintained to support follow-up interactions.
6. The generated response is displayed to the user.
7. Conversation details are stored for future reference.

## Generative AI Integration

AETHER uses the Gemini API to access a Large Language Model for natural language understanding and response generation.

The model generates responses based on the user's input and available conversational context. This allows the assistant to respond dynamically instead of relying on a fixed collection of predefined answers.

## Technology Stack

- **Programming Language:** Python
- **AI Integration:** Google Gemini API
- **Backend:** FastAPI
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Database Interaction:** SQLAlchemy

## Project Structure

```text
GenAI-Assistant/
│
├── backend/
│   ├── routes/
│   ├── services/
│   ├── models/
│   ├── database/
│   ├── main.py
│   └── config.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Running the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd GenAI-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project root and add:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

### 6. Start the backend

```bash
uvicorn backend.main:app --reload
```

### 7. Start the frontend

Open another terminal:

```bash
python -m http.server 8080 --directory frontend
```

Open the application at:

```text
http://127.0.0.1:8080
```

## Project Objective

The primary objective of AETHER is to demonstrate how Generative AI and Large Language Models can be integrated into a practical conversational application.

The project explores dynamic text generation, contextual interaction, conversational memory, and the development of an interactive AI-powered assistant.

## Future Enhancements

- Voice-based conversations.
- Document-based question answering.
- Integration with additional AI capabilities.
- More advanced memory management.
- Agentic capabilities and external tool integration.

## Acknowledgement

Developed as a Generative AI internship project at Evolve Robot Lab.

---

**AETHER – Your Intelligent Workspace**

*Making AI-powered conversations more natural, contextual, and intelligent.*
