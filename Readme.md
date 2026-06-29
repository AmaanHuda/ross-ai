# ROSS– AI Legal Literacy Assistant for India

## Features

- Ask legal questions in natural language
- Get simplified explanations of legal concepts
- AI responds with legal guidance for India
- Built-in disclaimer to avoid misuse
- Simple chatbot interface using Gradio

Example queries:

- “My employer hasn’t paid my salary for 2 months”
- “My landlord is not returning my deposit”
- “I got scammed online”

---

## Tech Stack

- **Python**
- **Gradio** – Chat UI
- **Google Gemini API**
- **OpenAI-compatible SDK**
- **python-dotenv**

---

## Project Structure

```bash
project/
│
├── main.py
├── .env
├── requirements.txt
```

---

## Installation

Clone the repository:

```bash
git clone <your-repo-url>
cd <project-folder>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

Get your Gemini API key from Google AI Studio.

---

## Run the Project

Start the chatbot:

```bash
python main.py
```

Gradio will launch a local web interface in your browser.

---

## D

## Future Improvements

- Legal document upload & analysis
- Case classification (employment, cyber crime, landlord disputes)
- Complaint drafting
- Multilingual support (English, Hindi, Hinglish)
- Structured legal reports
