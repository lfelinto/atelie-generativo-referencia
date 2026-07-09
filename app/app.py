"""
Ateliê Generativo — pipeline multimodal (texto -> imagem -> áudio)
Space no Hugging Face (SDK: Gradio, hardware CPU grátis).

Arquitetura pensada para o Space GRÁTIS (CPU):
  - Imagem: via Inference API do HF (não roda Stable Diffusion na CPU do Space)
  - TTS:    facebook/mms-tts-por (leve, PT-BR) — troca fácil por Bark se houver GPU
  - LLM:    modelo pequeno para expandir o tema em prompt visual

Segredos: defina HF_TOKEN em Settings -> Variables and secrets do Space.
NUNCA escreva o token no código.
"""
import os
import gradio as gr
from huggingface_hub import InferenceClient
from transformers import pipeline as hf_pipeline
import scipy.io.wavfile
import numpy as np

STYLE_TOKEN = "estilo_ukiyoe"
LORA_MODEL  = "SEU_USUARIO_HF/lora-estilo_ukiyoe-rank8"   # troque
BASE_MODEL  = "stable-diffusion-v1-5/stable-diffusion-v1-5"

HF_TOKEN = os.environ.get("HF_TOKEN")            # vem dos secrets do Space
client   = InferenceClient(token=HF_TOKEN)

# LLM leve para expandir o tema em descrição visual
expansor = hf_pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")
# TTS leve em PT-BR
tts = hf_pipeline("text-to-speech", model="facebook/mms-tts-por")

def expandir_tema(tema: str) -> str:
    instrucao = (f"Expanda o tema '{tema}' em uma unica frase de descricao visual rica, "
                 f"iniciando exatamente com '{STYLE_TOKEN},'. Responda apenas a frase.")
    out = expansor(instrucao, max_new_tokens=60, do_sample=True, temperature=0.7)
    txt = out[0]["generated_text"]
    if STYLE_TOKEN not in txt:
        txt = f"{STYLE_TOKEN}, {tema}"
    # pega o trecho a partir do token de estilo
    return txt[txt.find(STYLE_TOKEN):].split("\n")[0].strip()

def gerar(tema: str):
    prompt = expandir_tema(tema)
    # imagem via Inference API (usa o LoRA publicado no Hub)
    imagem = client.text_to_image(prompt, model=LORA_MODEL)
    # áudio
    fala = tts(prompt)
    audio = (fala["sampling_rate"], np.array(fala["audio"]).squeeze())
    return prompt, imagem, audio

demo = gr.Interface(
    fn=gerar,
    inputs=gr.Textbox(label="Tema", placeholder="ex.: feira de domingo"),
    outputs=[gr.Textbox(label="Prompt expandido"),
             gr.Image(label="Imagem gerada"),
             gr.Audio(label="Narração")],
    title="Ateliê Generativo — Solução de referência",
    description="Digite um tema curto. Um LLM expande em descrição visual, o LoRA gera a imagem no estilo treinado e um TTS narra.",
)

if __name__ == "__main__":
    demo.launch()
