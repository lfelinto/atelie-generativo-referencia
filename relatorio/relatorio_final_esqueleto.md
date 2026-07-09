# Relatório Final — Ateliê Generativo
**Equipe/Autor:** Prof. Romes Heriberto (solução de referência) · **Estilo:** Ukiyo-e

## 1. Introdução e escolha do estilo
Descrever o estilo escolhido, por que é coeso e viável, e o token de estilo adotado.

## 2. Dataset e proveniência
- Nº de imagens, resolução, fontes.
- Tabela-resumo de licenças (referência: `dados/fontes.csv`).
- Processo de legendagem (BLIP + revisão manual) com exemplos antes/depois.

## 3. Metodologia de treinamento
- Script `train_text_to_image_lora.py`, ambiente T4/fp16.
- **Duas configurações comparadas** (rank 4/1000 × rank 8/1500).
- **Justificativa dos hiperparâmetros** e da configuração final escolhida.
- Tempos de treino e uso de VRAM.

## 4. Resultados da avaliação
- Grade comparativa base × LoRA (inserir `grade_comparativa.png`).
- CLIPScore médio por modelo + interpretação.
- Checagem de memorização/overfitting: achados.
- Avaliação humana cega (5+ pessoas): médias de fidelidade e qualidade.
- Limitações reconhecidas honestamente.

## 5. Arquitetura do pipeline
Diagrama texto → (LLM) → prompt → (difusor+LoRA) → imagem → (TTS) → áudio.
Decisões de engenharia para o Space CPU (Inference API, mms-tts-por).

## 6. Reflexão ética (OBRIGATÓRIA)
- Quem é o "autor" das imagens geradas?
- O dataset respeita os criadores originais? (domínio público / CC0)
- Que vieses o modelo apresenta?
- Aplicação da **Lei nº 9.610/1998** (direitos autorais) e da **LGPD** ao artefato.
- Justificativa da regra de não imitar artistas vivos (Seção 3).

## 7. Uso de assistentes de IA
Declarar o que foi usado (ChatGPT/Claude/Copilot) e para quê.
