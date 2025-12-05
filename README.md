# 🧠 Aplicativo Transformer para Corrección Ortográfica en Español 🇪🇸

Este proyecto implementa un corrector ortográfico y gramatical en español utilizando la arquitectura Transformer (modelo `T5-Large`) con PyTorch, desplegado en FastAPI para backend y Gradio/HTML como frontend.

---

## 🚀 Funcionalidades

- Corrección de errores comunes en texto escrito en español.
- Ejecución optimizada en GPU (NVIDIA CUDA 12.x compatible).
- Interfaz web con Gradio y versión ligera en HTML para GitHub Pages.
- Backend API REST robusto con FastAPI.

---

## 📁 Estructura del Proyecto

corrector_ia/
│
├── app_fastapi/ # Backend con FastAPI
│ ├── main.py
│ └── requirements.txt
│
├── app_gradio/ # Frontend alternativo con Gradio
│ ├── app.py
│ └── requirements.txt
│
├── frontend/ # Frontend HTML (GitHub Pages)
│ └── index.html
│
├── README.md
└── .gitignore

yaml
Copiar código

---

## 🛠️ Instalación Local (Windows)

### 1. Crear entorno virtual

```powershell
python -m venv venv
.\venv\Scripts\activate
python -m pip install --upgrade pip
2. Instalar PyTorch
✅ Opción A – GPU (CUDA 12.1+)
powershell
Copiar código
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
Verifica con:

powershell
Copiar código
python -c "import torch; print(torch.cuda.is_available(), torch.cuda.get_device_name(0))"
Debe devolver: True NVIDIA GeForce RTX 4070 (u otra GPU).

🔁 Opción B – Solo CPU
powershell
Copiar código
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
🌐 Backend con FastAPI
powershell
Copiar código
pip install -r app_fastapi/requirements.txt
cd app_fastapi
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
Verifica con:

powershell
Copiar código
curl http://127.0.0.1:8000/health
Debe responder:

json
Copiar código
{"status": "ok", "device": "cuda", "model": "t5-large"}
🖼️ Frontend Gradio (Interfaz Web Alternativa)
En otra terminal con el entorno activado:

powershell
Copiar código
cd app_gradio
pip install -r requirements.txt
python app.py
🧪 Ejemplo de uso desde PowerShell
powershell
Copiar código
$body = @{ texto = "Los niño jugarón en el parke." } | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:8000/corregir -Method POST -Body $body -ContentType "application/json"
Debe devolver:

json
Copiar código
{ "resultado": "Los niños jugaron en el parque." }
🌍 Despliegue en GitHub Pages
Copia frontend/index.html a una rama gh-pages en tu repo.

Edita la URL del backend si está desplegado en la nube:

js
Copiar código
const req = await fetch("https://tu-api.com/corregir", {...})
📚 Créditos
Modelo: google/t5-large

Librerías: Hugging Face Transformers, FastAPI, Gradio

✅ TODOs (futuro)
 Resaltado de palabras corregidas.

 Entrenamiento adicional en corpus específico (Perú, España, etc.).

 Panel de administración para logs y métricas.

🧠 Autor
Desarrollado por Isra — Estudiante e investigador en Ingeniería de Sistemas.

yaml
Copiar código

---

¿Deseas que te lo empaquete en un `.md` para descarga directa o lo subimos al proyecto GitHub auto
