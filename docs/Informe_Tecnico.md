# Informe Técnico — Aplicativo basado en Arquitectura Transformer

## Introducción
Tarea: corrección ortográfica/gramatical (seq2seq). Entrada con errores → salida corregida.

## Arquitectura
Self-attention, multi-head, positional encoding, encoder–decoder, Add&Norm, FFN.

## Implementación
PyTorch + Transformers; API FastAPI (`POST /corregir`) y UI Gradio (demo).

## Despliegue
Hugging Face Spaces (Gradio) o Google Cloud Run (FastAPI).

## Dataset (opcional)
Pares entrada→objetivo con errores sintéticos o corpus en español.

## Métricas
Exact-match, ROUGE/BLEU, % correcciones válidas, latencia.

## Desafíos
Tamaño de modelos, setup CUDA en Windows; soluciones: variantes base, wheels cu124/cu121.

## Conclusiones
Transformer es idóneo; se implementó pipeline completo.
