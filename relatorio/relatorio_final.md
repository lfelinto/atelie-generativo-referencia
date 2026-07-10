# Relatório Final — Ateliê Generativo
**Disciplina:** Inteligência Artificial Generativa e Modelos Multimodais — UniCEUB
**Autor:** Romes Heriberto (solução de referência) · **Estilo:** Ukiyo-e (gravura japonesa do período Edo) · **Token:** `estilo_ukiyoe`

---

## 1. Introdução e escolha do estilo

O estilo escolhido foi o **Ukiyo-e**, a xilogravura japonesa do período Edo (1615–1868), representado neste projeto pela obra de Katsushika Hokusai (1760–1849). A escolha atende aos dois critérios do enunciado. É um estilo **coeso**: as gravuras compartilham traço de contorno firme, áreas de cor chapada, gradientes de céu (a técnica *bokashi*), paleta com forte presença do azul-da-prússia e composições paisagísticas recorrentes. E é **viável**: por se tratar de obra em domínio público, há acervo abundante e de alta resolução em instituições que liberam imagens sob CC0.

O corpus reúne vinte gravuras, todas de Hokusai, extraídas de duas séries de grande unidade visual — *Trinta e Seis Vistas do Monte Fuji* e *Cem Poemas Explicados pela Ama* —, o que reforça a consistência necessária para um LoRA aprender o estilo sem ruído de estilos concorrentes.

## 2. Dataset e proveniência

As vinte imagens provêm da coleção **Open Access do Metropolitan Museum of Art**, todas marcadas como domínio público e disponibilizadas sob **CC0**. A proveniência completa (título, URL da obra, URL da imagem, autor, licença e data de coleta) está registrada em `dados/fontes.csv`, uma linha por imagem, conforme exigido. O download é reprodutível pelo script `dados/baixar_imagens.py`.

As legendas foram iniciadas com o modelo BLIP (notebook 01) e **revisadas manualmente**, prefixadas com o token `estilo_ukiyoe`. A revisão foi necessária porque o BLIP tende a descrever a cena de forma genérica e ocasionalmente incorreta; a versão final descreve o conteúdo específico de cada gravura (por exemplo, "uma grande onda encurvada sobre três barcos, com o monte fuji pequeno ao fundo"). As legendas revisadas estão em `dados/legendas.txt`.

## 3. Metodologia de treinamento

O treinamento usou o script oficial `train_text_to_image_lora.py` da biblioteca *diffusers*, sobre o Stable Diffusion v1.5, em GPU T4 (Colab), com precisão `fp16` e *checkpoints* a cada 500 passos. Foram treinadas **duas configurações** para comparação:

| | Config A | Config B |
|---|---|---|
| rank | 4 | 8 |
| max_train_steps | 1000 | 1500 |
| learning_rate | 1e-4 (cosine) | 1e-4 (cosine) |
| batch × grad_accum | 1 × 4 | 1 × 4 |
| seed | 42 | 42 |

**Justificativa dos hiperparâmetros.** O `rank` controla a dimensão das matrizes de baixo posto que o LoRA injeta: um rank maior tem mais capacidade de capturar detalhes do estilo, mas, com um dataset pequeno (20 imagens), aumenta o risco de *overfitting* — o modelo passa a memorizar as gravuras em vez de generalizar o estilo. Por isso a Config A parte de um rank conservador (4) e a Config B testa o dobro (8). O número de passos segue a mesma lógica: 1000 passos tendem a produzir um estilo ainda tímido, enquanto 1500 reforçam a assinatura visual sem chegar ao excesso observável nas imagens de validação. A `learning_rate` de 1e-4 é o valor típico e estável para LoRA em SD 1.5 — taxas mais altas desestabilizam o treino. A precisão `fp16` é indispensável para o modelo caber nos 16 GB de VRAM da T4. A `seed` fixa (42) garante que a comparação entre configurações — e, depois, entre modelo base e modelo com LoRA — seja feita sob a mesma condição de ruído inicial.

> **A preencher após o treino:** tempo de cada configuração, uso de VRAM observado, e a decisão final (qual config foi escolhida e por quê, com base nas imagens de validação e nas métricas da Seção 4).

## 4. Resultados da avaliação

**Prompts de teste (fixos, mesma seed por linha).** Usados na grade comparativa base × LoRA:

1. `estilo_ukiyoe, um pescador em um pequeno barco ao amanhecer`
2. `estilo_ukiyoe, uma montanha nevada ao fundo de um vilarejo à beira-mar`
3. `estilo_ukiyoe, uma garça voando sobre um lago tranquilo`
4. `estilo_ukiyoe, uma rua movimentada com lanternas de papel`
5. `estilo_ukiyoe, uma cerejeira florida curvada ao vento`
6. `estilo_ukiyoe, uma grande onda quebrando sobre uma ponte de madeira`

Os três primeiros exercitam elementos centrais do corpus (barcos, Monte Fuji, água, aves); os três últimos testam a **generalização** para cenas que não aparecem literalmente no dataset, revelando se o modelo aprendeu o estilo ou apenas decorou as imagens.

> **A preencher após o treino:** grade comparativa 6×2 (`grade_comparativa.png`); CLIPScore médio de cada modelo e sua interpretação; achados da checagem de memorização (10 gerações com prompts próximos das legendas de treino); resultados da avaliação humana cega (5+ avaliadores, escala 1–5 de fidelidade ao estilo e qualidade), com médias por modelo; e as limitações reconhecidas.

## 5. Arquitetura do pipeline

O fluxo do usuário é: **tema curto → (LLM) descrição visual → (difusor + LoRA) imagem → (TTS) narração**, exibidos juntos na interface Gradio. Decisões de engenharia para o Space gratuito (CPU): a geração de imagem usa a **Inference API** do Hugging Face em vez de rodar o Stable Diffusion na CPU do Space (inviável em tempo aceitável), e a síntese de voz usa **`facebook/mms-tts-por`**, leve e em português, no lugar do Bark. Os segredos (token) ficam apenas em *Settings → Variables and secrets*. O código está em `app/app.py`.

## 6. Reflexão ética

**Quem é o "autor" das imagens geradas?** A autoria do artefato é distribuída e não se confunde com autoria artística individual. Contribuem: Hokusai e a tradição Ukiyo-e (a linguagem visual aprendida), a equipe/professor (a curadoria do dataset, as legendas, a escolha de hiperparâmetros e os prompts) e o próprio sistema generativo (a síntese estatística). Nenhuma imagem gerada reproduz uma gravura específica; o modelo aprende uma *distribuição* de características de estilo. Do ponto de vista jurídico brasileiro, obras geradas autonomamente por máquina não recebem proteção autoral, pois a Lei nº 9.610/1998 pressupõe autor pessoa física (criação do espírito humano); o que pode haver de protegível é o arranjo humano em torno do artefato — a seleção e organização do dataset e o texto das legendas, por exemplo.

**O dataset respeita os criadores originais?** Sim. Todas as imagens são de Hokusai, falecido em 1849; suas obras estão em **domínio público** há mais de um século. Além disso, foram obtidas do acervo Open Access do Met sob **CC0**, que renuncia expressamente a direitos sobre as reproduções fotográficas. Não há, portanto, violação de direitos patrimoniais. Mantém-se, ainda assim, a **atribuição** (autoria e proveniência em `fontes.csv`) como boa prática ética, mesmo quando não exigida pela licença. Vale notar que o enunciado veda treinar o modelo para imitar **artistas vivos identificáveis** ou reproduzir personagens/IP de terceiros — regra que este projeto respeita justamente por escolher uma tradição histórica de domínio público, e não um autor contemporâneo.

**Que vieses o modelo apresenta?** O corpus é estreito por construção: vinte gravuras de um único artista, com predomínio de paisagens (Monte Fuji, mar, barcos, montanhas) e poucas figuras humanas. Espera-se, portanto, que o modelo (i) reproduza melhor cenas de paisagem do que retratos ou interiores; (ii) tenda a inserir elementos recorrentes do dataset (montanhas ao fundo, água, embarcações) mesmo quando o prompt não os pede; e (iii) reflita um recorte cultural e histórico específico do Japão Edo, não representando a diversidade do próprio Ukiyo-e (que inclui retratos de atores, *bijin-ga*, cenas urbanas). Esses vieses devem ser declarados no *model card* e verificados na grade comparativa.

**Aplicação da LGPD.** A Lei Geral de Proteção de Dados incide sobre **dados pessoais**. No dataset de gravuras históricas não há titulares de dados vivos, de modo que o risco é baixo. A LGPD torna-se relevante, contudo, na **etapa de avaliação humana**: o formulário cego coleta opiniões de pessoas reais. Recomenda-se coletar o **consentimento** dos avaliadores, informar a finalidade (uso acadêmico), minimizar os dados (não coletar identificação desnecessária) e não vincular respostas a indivíduos identificáveis. Também é vedado, pelo enunciado e pela LGPD, treinar ou demonstrar o modelo com imagens de pessoas reais identificáveis sem consentimento.

## 7. Uso de assistentes de IA

*A preencher conforme a política da Seção 6 do enunciado: declarar quais ferramentas foram usadas e para quê. A responsabilidade pelo conteúdo entregue é integral do autor.*
