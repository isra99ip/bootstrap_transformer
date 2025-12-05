import gradio as gr
from transformers import T5Tokenizer, T5ForConditionalGeneration
import torch, os
from difflib import SequenceMatcher
from html import escape

MODEL_ID = os.getenv("MODEL_ID","google/flan-t5-base")  # base para demo en CPU/Spaces
MAX_LEN = int(os.getenv("MAX_LENGTH","256"))
NUM_BEAMS = int(os.getenv("NUM_BEAMS","4"))
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

tokenizer = T5Tokenizer.from_pretrained(MODEL_ID)
model = T5ForConditionalGeneration.from_pretrained(MODEL_ID).to(DEVICE)

def word_diff_html(original, corrected):
    a, b = original.split(), corrected.split()
    sm = SequenceMatcher(None, a, b)
    parts = []
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag == "equal":
            parts.append(escape(" ".join(b[j1:j2])))
        elif tag in ("replace","insert"):
            parts.append(f"<mark style='background:#fde68a'>{escape(' '.join(b[j1:j2]))}</mark>")
    return " ".join(" ".join(parts).split())

def corregir(texto):
    if not texto.strip(): return "", ""
    prompt = "corregir: " + texto
    inputs = tokenizer.encode(prompt, return_tensors="pt").to(DEVICE)
    with torch.inference_mode():
        out = model.generate(inputs, max_length=MAX_LEN, num_beams=NUM_BEAMS, early_stopping=True)
    res = tokenizer.decode(out[0], skip_special_tokens=True)
    return res, word_diff_html(texto, res)

with gr.Blocks(title="Corrector IA (Transformer)") as demo:
    gr.Markdown("# Corrector Ortográfico con IA (Transformer)")
    inp = gr.Textbox(label="Texto de entrada", value="Los niño jugarón en el parke, despues fueron a su ksa.", lines=6)
    btn = gr.Button("Corregir")
    out_text = gr.Textbox(label="Resultado", lines=6)
    out_html = gr.HTML(label="Cambios resaltados")
    btn.click(fn=corregir, inputs=inp, outputs=[out_text, out_html])

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
