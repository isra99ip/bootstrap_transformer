from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import T5Tokenizer, T5ForConditionalGeneration
import torch, os

MODEL_ID = os.getenv("MODEL_ID", "t5-large")  # usa 'google/flan-t5-base' si quieres algo más ligero
MAX_LEN = int(os.getenv("MAX_LENGTH", "512"))
NUM_BEAMS = int(os.getenv("NUM_BEAMS", "4"))
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

app = FastAPI(title="Corrector IA (T5/Transformers)")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

tokenizer = T5Tokenizer.from_pretrained(MODEL_ID)
model = T5ForConditionalGeneration.from_pretrained(MODEL_ID).to(DEVICE)

class Texto(BaseModel):
    texto: str

@app.get("/health")
def health():
    return {"status":"ok","device":DEVICE,"model":MODEL_ID}

@app.post("/corregir")
def corregir(payload: Texto):
    prompt = "corregir: " + payload.texto
    inputs = tokenizer.encode(prompt, return_tensors="pt").to(DEVICE)
    with torch.inference_mode():
        out = model.generate(inputs, max_length=MAX_LEN, num_beams=NUM_BEAMS, early_stopping=True)
    result = tokenizer.decode(out[0], skip_special_tokens=True)
    return {"resultado": result}
