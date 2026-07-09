---
license: creativeml-openrail-m
base_model: stable-diffusion-v1-5/stable-diffusion-v1-5
tags:
  - stable-diffusion
  - lora
  - text-to-image
  - diffusers
---

# LoRA — Estilo Ukiyo-e (Ateliê Generativo)

Adaptação LoRA do Stable Diffusion v1.5 para o estilo **Ukiyo-e** (gravura japonesa do
período Edo, domínio público).

## Uso
```python
from diffusers import StableDiffusionPipeline
import torch
pipe = StableDiffusionPipeline.from_pretrained(
    "stable-diffusion-v1-5/stable-diffusion-v1-5", torch_dtype=torch.float16).to("cuda")
pipe.load_lora_weights("SEU_USUARIO_HF/lora-estilo_ukiyoe-rank8")
img = pipe("estilo_ukiyoe, uma grande onda sobre barcos ao amanhecer").images[0]
```
Prefixe os prompts com o token de estilo **`estilo_ukiyoe`**.

## Dataset
- N imagens (512×512), todas em domínio público / CC0. Ver `dados/fontes.csv`.
- Legendas geradas com BLIP e **revisadas manualmente**.

## Treinamento (config final)
| Hiperparâmetro | Valor |
|---|---|
| rank | 8 |
| max_train_steps | 1500 |
| learning_rate | 1e-4 (cosine) |
| batch / grad_accum | 1 / 4 |
| precisão | fp16 |
| seed | 42 |

Comparado com config rank=4 / 1000 passos (ver relatório).

## Usos pretendidos e limitações
- **Pretendido:** fins educacionais e artísticos, geração de imagens estilizadas.
- **Limitações / vieses:** dataset pequeno pode causar repetição de composições; o estilo
  reflete o recorte histórico das fontes; pode falhar em temas fora do domínio das imagens.
- **Restrições éticas:** não imita artistas vivos nem reproduz IP de terceiros (Seção 3 do enunciado).
