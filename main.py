from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from recommend import recommend

app = FastAPI()


# Message schema
class Message(BaseModel):
    role: str
    content: str


# Request schema
class ChatRequest(BaseModel):
    messages: List[Message]


# Health API
@app.get("/health")
def health():
    return {
        "status": "ok"
    }


# Chat API
@app.post("/chat")
def chat(req: ChatRequest):

    latest_message = req.messages[-1].content.lower()

    # Off-topic refusal
    off_topic_words = [
        "salary",
        "legal",
        "lawsuit",
        "politics",
        "movie"
    ]

    if any(word in latest_message for word in off_topic_words):

        return {
            "reply": "I can only help with SHL assessment recommendations.",
            "recommendations": [],
            "end_of_conversation": True
        }

    # Clarification logic
    if len(latest_message.split()) < 4:

        return {
            "reply": "Please provide role, skills, or experience level for better assessment recommendations.",
            "recommendations": [],
            "end_of_conversation": False
        }

    # Comparison logic
    if "difference" in latest_message:

        return {
            "reply": "OPQ focuses on personality traits and workplace behavior, while cognitive assessments measure reasoning and problem-solving abilities.",
            "recommendations": [],
            "end_of_conversation": False
        }

    # Generate recommendations
    recommendations = recommend(latest_message)

    return {
        "reply": "Here are recommended SHL assessments based on your hiring needs.",
        "recommendations": recommendations,
        "end_of_conversation": False
    }