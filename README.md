# Aplicativo Transformer — Corrección en Español

## Local (Windows)
python -m venv venv
.\venv\Scripts\activate
python -m pip install --upgrade pip

# PyTorch
# GPU (si tienes NVIDIA moderna):
python -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
# CPU (si no tienes GPU o falla):
# python -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Backend FastAPI
pip install -r app_fastapi/requirements.txt
cd app_fastapi
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# UI Gradio
# (en otra terminal con el venv activo)
pip install -r app_gradio/requirements.txt
python app_gradio\app.py
