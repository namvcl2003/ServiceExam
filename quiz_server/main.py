from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import generator, chatbot

app = FastAPI(title="Quiz & Chatbot API", version="1.0.0")

# Bật CORS cho Flutter / web
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)

# Mount các router
app.include_router(generator.router, prefix="/quiz", tags=["Quiz Generator"])
app.include_router(chatbot.router, prefix="/bot", tags=["Chatbot"])

@app.get("/")
def root():
    return {"status": "ok", "message": "Quiz & Chatbot API is running"}