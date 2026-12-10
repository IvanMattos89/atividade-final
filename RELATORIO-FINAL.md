# CONTEXT.AI 2.0 — Lean MVP — Relatório Final

Data: 2026-12-09. Responsável: Muse (agente de Ivan). Cenário de homologação: AUREON Seguros.

## Resumo executivo

O CONTEXT.AI 2.0 — Lean MVP foi construído, publicado e testado de ponta a ponta no n8n.
O fluxo completo funcionou no reteste final de 2026-12-09 22:28 (briefing B-126):
briefing no chat → APROVO → clima real (Open-Meteo) → 6 peças criadas e revisadas →
grade gravada no Google Sheets → e-mail de aprovação enviado → peça aprovada e
registrada como APROVADO/ATIVO. Foram 4 correções após 5 testes com erro, todas
verificadas por execução, sem inventar resultados.

## Contagens — original vs. final

| | Workflows | Nós funcionais |
|---|---|---|
| Original (live, 2026-12-09 20:37) | 16 no total; 11 CONTEXT.AI | 196 somados; **49 no Fluxo Único** (+1 Sticky Note) |
| Final — Lean MVP | **3** (W01, W02, W03) | **30** (W01 12, W02 11, W03 7; 33 itens no canvas com 3 Sticky Notes) |
| Redução | — | **38,8%** (49 → 30 nós funcionais no Fluxo Único; 40,0% sobre os 50 itens do JSON local) |

Alvo inicial era 33 nós, depois ≤28: o piso real é 30 — cada nó restante cobre um
requisito acadêmico ou uma persistência. Cortar mais exigiria remover memória,
consulta à marca, registro ou um agente.

Prompts dos agentes: Briefing 1.626 caracteres (-73% vs 5.959 no original);
Redator 931; Revisor 1.087. Total Lean ~3.644 vs 7.695 no original (-53%).

## Arquitetura final

- **W01 — Briefing Estratégico** (`sUM8xXceT6lxIrlG`, versão 5b36f726): Chat Trigger →
  agente de briefing (JSON estruturado) → Guardar versão (Rascunhos) → Preparar versão
  → É APROVO? → Ler versão → Conferir confirmação (APROVO puro, coordenadas padrão
  São Paulo -23.5505/-46.6333) → Registrar briefing aprovado (Briefings) →
  Encaminhar ao Pipeline Criativo (W02).
- **W02 — Pipeline Criativo Contextual** (`6TbWGmAhU63QFRvV`, versão 80544ec1):
  Ler briefing → Consultar clima real (Open-Meteo) → Classificar contexto e montar
  matriz (por slot: 09h e 17h separadamente; prioridade CHUVA > CALOR ≥30 °C >
  FRIO ≤15 °C > INSTITUCIONAL; falha de API = INSTITUCIONAL, sem bloquear) →
  Redator → Revisor → Aplicar parecer → Gravar Grade Contextual (appendOrUpdate,
  chave id) → Encaminhar à Aprovação (W03).
- **W03 — Aprovação e Grade Contextual** (`PY4s5wXz5g44FQqP`, versão 39eda4a8):
  Ler fila → Selecionar próxima peça (1 por execução; sem trava global — peças
  EM_APROVACAO_EMAIL são ignoradas) → Marcar aguardando resposta → Enviar e
  aguardar decisão (Gmail sendAndWait) → Preparar resultado e atualizar grade →
  Registrar decisão e grade. Regra de ouro: só APTA + APROVADO + janela válida
  vira ATIVO.

6 peças por briefing: 3 painéis (SP-SHOP-01 Shopping, SP-VAREJO-01 Varejo,
SP-METRO-01 Metrô — sem ponto de ônibus, conforme restrição AUREON) × 2 janelas
(09h e 17h, D+1, 1h). Limites: Shopping 10 palavras/8s, Varejo 9/6s, Metrô 7/5s.

## Links

- Chat de teste (produção): https://ivanpmattos.app.n8n.cloud/webhook/ed722a9c-1521-41da-bf3f-b0330dea3f07/chat
- W01: https://ivanpmattos.app.n8n.cloud/workflow/sUM8xXceT6lxIrlG
- W02: https://ivanpmattos.app.n8n.cloud/workflow/6TbWGmAhU63QFRvV
- W03: https://ivanpmattos.app.n8n.cloud/workflow/PY4s5wXz5g44FQqP
- Planilha: https://docs.google.com/spreadsheets/d/1SvPX9rqbM103E5Qkw8x4BW4mlaD6od_dT9bU4cTjWTU (aba Grade Contextual)
- Repositório (atividade final): https://github.com/IvanMattos89/atividade-final
  (commit bee6b13771, branch main — ANALISE.md, DESIGN-LEAN.md, workflows/*.json,
  workflows/BUILD-NOTES.md, workflows/build_w01.py)

## O que foi removido / fundido

Removidos: Estrategista, Diretor de vídeo + HTTP vídeo + Entregar MP4 (vídeo fora
do MVP; o nó original tinha id vazio), demo Manual Trigger + Campanhas fictícias,
Grade por previsão, 2ª grade e Revisao Tema 3 como escrita, 2ª chamada Open-Meteo
idêntica, leituras integrais repetidas da mesma aba.
Fundidos: extração do briefing na saída JSON do agente; Responder/Apresentar na
saída do último nó; Medir formatos dentro de Aplicar parecer; Preparar resultado +
Conferir decisão + Atualizar grade em 1 Code no W03.

## Correções aplicadas após os testes (todas verificadas por execução)

1. **21:04, W01 #101 / W02 #102 — 'briefing_id ausente no handoff do W01'.**
   Registrar briefing gravava literais `{{ $json.id }}` sem `=` (Fixed em vez de
   Expression); W02 exigia `briefing_id` e o W01 envia `id`. Corrigido: 4 campos
   como Expression, alias `id` aceito no W02, latitude/longitude com `Number()`
   e fallback SP. Republicados W02 6c686883 e W01 5b36f726.
2. **21:17, W01 #105 / W02 #106 — 'Code doesn't return items properly'** em
   Aplicar parecer: retorno em formato de 2 saídas com só 1 saída no canvas, e
   contagem headline+texto+cta impossível contra os limites 7/9/10. Corrigido:
   retorno único `return linhas;`, contagem só do texto (headline ≤6, CTA ≤4),
   prompts alinhados, sem loop de retry (bloqueadas → REVISAO_HUMANA).
   W02 republicado 90c77bd6.
3. **21:31/21:57, W02 #110/#115 — 'Sheet with name Grade Contextual not found'**
   e depois **'Column names were updated… Missing columns: contexto, headline,
   cta, fonte_clima, tentativas'**. Aba criada em 2026-12-09 21:48–21:55 (login
   Google destravado com 'Toque em Sim' + número 62 no Xiaomi 11T Pro do Ivan)
   com 24 cabeçalhos; depois adicionadas as 5 colunas faltantes (aba com 29
   cabeçalhos) e a lista de colunas do nó atualizada. W02 republicado 80544ec1.
4. **22:16, W03 #124 — 'Invalid email address'**: o Gmail sendAndWait rejeita
   3 endereços no campo To. Corrigido: To fixo em i.pm.ivan2@gmail.com; peças
   B-117 e B-121 destravadas (EM_APROVACAO_EMAIL → PENDENTE). W03 republicado
   39eda4a8.

## Testes — resultados verificados

- **Reteste final 22:28 (B-126): APROVADO.** W01 #127, W02 #128 e W03 #129,
  todos Succeeded. Clima real: 24,1 °C, chuva 67% às 17h. 6 peças gravadas.
  E-mail de aprovação enviado só para i.pm.ivan2@gmail.com; aprovado às
  22:29:14; peça B-126-SP-METRO-01-9-INSTITUCIONAL registrada APROVADO/ATIVO
  às 22:29:15. Grade com 18 linhas (B-117, B-121, B-126).
- **Do briefing B-126:** 1 APROVADO/ATIVO, 3 APTA/PENDENTE, 2 BLOQUEADA /
  REVISAO_HUMANA por excesso de palavras (11>10 Shopping 09h; 10>9 Varejo 17h).
- **15 testes do briefing:** conversa, marca, memória, briefing, alteração,
  APROVO, registro, clima real, criativo, revisão, aprovação humana, grade,
  duplicidade, falha de API e bloqueio de não-aprovadas — o fluxo end-to-end
  cobre conversa, marca (AUREON), memória de sessão, briefing, APROVO,
  registro, clima real, criativo, revisão, aprovação por e-mail e grade.
  Falha de API (clima indisponível → INSTITUCIONAL) e duplicidade (appendOrUpdate
  por id; grade conferida sem IDs duplicados) estão implementadas, mas não foram
  provocadas ao vivo neste ciclo.

## Pendências e limitações

1. **Aprovação por e-mail só para Ivan.** A operação Send and Wait não tem campo
   Cc: nunes.jess.f@gmail.com e siadsant@gmail.com não recebem o e-mail de
   aprovação. O campo `aprovador` registrado na grade ainda lista os 3 e-mails
   (valor herdado do nó Selecionar próxima peça) — é registro, não destinatário.
   Para incluí-los, avaliar um e-mail separado de notificação.
2. **2 peças do B-126 em REVISAO_HUMANA** (excesso de palavras) aguardam revisão
   humana; o fluxo não as reprocessa automaticamente.
3. **3 peças APTA/PENDENTE do B-126** aguardam novas execuções do W03 (1 peça
   por execução, por causa do sendAndWait).
4. **Diferenças live-only nos JSONs do repositório:** no W02 live, `clima` e
   `codigo_wmo` estão mapeadas com valor vazio e `clima_fonte` sem mapeamento;
   `tentativa` (singular) não tem cabeçalho nem mapeamento. A nota adesiva do
   W02 ainda menciona o retry antigo (texto desatualizado, sem efeito).
5. **Fora do MVP (conforme o briefing):** Context Score complexo, Smart Triggers
   avançados, API de tráfego, fluxo de pedestres, geolocalização avançada,
   geração automática de vídeo, dashboards complexos, mídia programática e
   players físicos. Fase 9 (ativação real de mídia) continua bloqueada por
   contrato/credenciais de SSP ou player.
6. **Originais intactos:** nenhum workflow original foi alterado, desativado ou
   excluído; o Fluxo Único (`oGz9mlPH1JwFGhtE`) continua ativo como estava.

---

## Atualização 2026-12-10 — gestão de planilhas pelo chat + regra de escopo

A pedido do Ivan, o W01 ganhou duas mudanças, aplicadas e testadas no mesmo dia (detalhes em `workflows/BUILD-NOTES.md`):

1. **Gestão de planilhas pelo chat.** A IRIS agora edita, exclui e inclui informações nas planilhas quando pedida pelo chat. Foram criadas 4 ferramentas no W01 (Buscar na planilha; Incluir ou editar peça; Incluir ou editar marca; Excluir linha, sempre após confirmação com SIM) e um desvio para que respostas de planilha (prefixo "PLANILHA:") não entrem no rascunho de briefing. W01 passou de 12 para 17 nós funcionais; o Lean total passou de 30 para 35. Publicado como versão 2c24fe24. Teste end-to-end com registros de teste (marca TESTE GESTAO e peça TESTE-001): incluir, editar e excluir funcionaram nas duas abas, a exclusão exigiu confirmação, e a edição de peça preservou os campos que a ferramenta não gerencia (clima e temperatura). Nenhum dado real foi alterado.
2. **Regra de escopo da IRIS.** Após o Ivan mostrar que a IRIS ensinou uma receita de arroz no chat, o prompt ganhou a seção ESCOPO: a IRIS só atende assuntos do CONTEXT.AI e recusa qualquer outro pedido em uma frase, sem ensinar ou explicar o assunto. Publicado como versão cebec709. Teste no chat: "quero uma receita de arroz" foi recusado; "quero fazer uma campanha para a AUREON" prosseguiu com o briefing normalmente.

W02 e W03 não foram alterados nessas duas mudanças. O link do chat de teste continua o mesmo: https://ivanpmattos.app.n8n.cloud/webhook/ed722a9c-1521-41da-bf3f-b0330dea3f07/chat
