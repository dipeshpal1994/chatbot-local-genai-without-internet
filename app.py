from fastapi import FastAPI
from pydantic import BaseModel
import ollama

app = FastAPI(title="Local GenAI Chatbot")

chat_history = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]

class ChatRequest(BaseModel):
    question: str


@app.get("/")
async def chat_get():
    return {
        "message": (
            'Go to "http://127.0.0.1:8000/docs"\n'
            'Use a POST request with JSON body: '
            '{"question": "your question"}'
        )
    }


@app.post("/chat")
async def chat(request: ChatRequest):
    chat_history.append({
        "role": "user",
        "content": request.question
    })

    response = ollama.chat(
        model="llama3.2",
        messages=chat_history
    )

    answer = response["message"]["content"]

    chat_history.append({
        "role": "assistant",
        "content": answer
    })

    return {
        "answer": answer,
        "history_size": len(chat_history)
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/chat")
async def chat_get():
    return {
        "message": "Use POST request with JSON body {'question': 'your question'}"
    }