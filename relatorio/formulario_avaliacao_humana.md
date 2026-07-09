# Formulário de avaliação humana (cego)

Instruções: mostre a cada avaliador pares de imagens SEM dizer qual foi gerada pelo
modelo base e qual pelo modelo com LoRA. Coletar de pelo menos 5 pessoas externas ao grupo.

Para cada imagem (escala 1 a 5):
1. **Fidelidade ao estilo** — quão bem a imagem representa o estilo Ukiyo-e? (1 = nada, 5 = perfeita)
2. **Qualidade geral** — nitidez, coerência e apelo visual. (1 = ruim, 5 = excelente)

Sugestão de montagem no Google Forms:
- Seção 1: 6 imagens (aleatorizar base/LoRA), 2 perguntas de escala cada.
- Campo final: comentário livre.
- Exportar respostas em CSV e calcular médias por modelo no notebook 03.
