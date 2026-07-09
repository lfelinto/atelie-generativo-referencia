# Ateliê Generativo — solução de referência

Fine-tuning de um modelo de difusão (Stable Diffusion) com **LoRA** em um estilo visual
próprio, integrado a um **pipeline multimodal** (texto → imagem → áudio) publicado no
Hugging Face Spaces.

- **Estilo:** Ukiyo-e (token `estilo_ukiyoe`) — *ajustável em uma variável*
- **Space (demo):** _adicione o link aqui_
- **LoRA no Hub:** _adicione o link aqui_

## Como executar
1. `notebooks/01_dataset.ipynb` — monta e legenda o dataset (BLIP + revisão manual).
2. `notebooks/02_treino_lora.ipynb` — treina 2 configs (rank 4 e 8) na T4 e publica no Hub.
3. `notebooks/03_avaliacao.ipynb` — grade comparativa, CLIPScore e checagem de memorização.
4. `app/app.py` — aplicação Gradio; publique no Spaces com o token em *Secrets*.

## Estrutura
```
atelie-generativo-referencia/
├── README.md
├── MODEL_CARD.md
├── dados/
│   ├── fontes.csv          # proveniência e licença de CADA imagem
│   ├── legendas.txt        # captions revisadas
│   └── imagens/            # 20–40 imagens 512x512
├── notebooks/
│   ├── 01_dataset.ipynb
│   ├── 02_treino_lora.ipynb
│   └── 03_avaliacao.ipynb
├── app/
│   ├── app.py
│   └── requirements.txt
└── relatorio/
    └── relatorio_final_esqueleto.md
```

## Segurança
Tokens e chaves **somente** em Settings → Variables and secrets do Space. Chave exposta
em código público zera o critério de segurança do barema.

## Dataset (já curado)
`dados/fontes.csv` traz **20 xilogravuras de Hokusai** (CC0, The Met Open Access), todas
do mesmo universo visual (Trinta e Seis Vistas do Monte Fuji + Cem Poemas). Para baixar:

```bash
python dados/baixar_imagens.py   # baixa as imagens CC0 para dados/imagens/
```
Depois rode `notebooks/01_dataset.ipynb` para redimensionar 512×512 e revisar as legendas.
