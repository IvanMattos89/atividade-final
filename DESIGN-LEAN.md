# Arquitetura da versão congelada

```mermaid
flowchart TD
  A[W01 · IRIS] -->|Briefing confirmado| B[W02 · Redator e revisor]
  C[Open-Meteo] --> B
  B -->|Versões| D[(Grade Contextual)]
  B --> E[W03 · Fila e reservas]
  C --> E
  H[Revisão horária] --> E
  E -->|Um e-mail por aprovador| F[Revisão humana]
  F --> G[W03b · Decisão]
  G --> D
  G -->|Aviso| A
  G -->|Revisar fila| E
  D --> I[Veiculação aprovada]
  D --> J[Histórico]
```

W00 recebe erros dos quatro fluxos principais. O desenho representa a sequência funcional. As conexões executáveis estão nos arquivos JSON.

O W03 verifica a previsão por hora. Precipitação positiva, probabilidade de pelo menos 50% ou um código meteorológico de chuva ou precipitação equivalente ativam o cenário de chuva. A ausência de previsão impede a seleção. A revisão de uma reserva mantém o painel e verifica disponibilidade e compatibilidade do texto com o turno.

A aba interna reúne todos os estados. As visões de veiculação exigem parecer técnico, aprovação identificada e limites de formato. A data de fim separa a grade vigente do histórico.
