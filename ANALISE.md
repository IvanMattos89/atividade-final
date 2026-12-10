# CONTEXT.AI 2.0 — Lean MVP: Análise do workflow atual (fonte local)

> **Fonte única desta análise:** `~/workspace/context-ai-n8n-fluxo-unico/CONTEXT.AI-Fluxo-Unico-merged.json`
> (exportação local, 73.337 bytes) + `prompts-agentes.md` (8.997 bytes).
> **Nada aqui foi verificado no n8n live.** O que depende do estado atual da nuvem está marcado
> com ⚠️ **CONFIRMAR LIVE** e listado na §8.
> Workflow: **CONTEXT.AI — Fluxo Único**, ID `oGz9mlPH1JwFGhtE`,
> URL https://ivanpmattos.app.n8n.cloud/workflow/oGz9mlPH1JwFGhtE
> `versionId` no JSON local: `c7c2f00a-88db-46bb-b810-82906679700d` — **`active: false`** (snapshot inativo).
> Data do merge local: 2026-12-09 (README do diretório-fonte).

## 1. Contagem verificada

| Métrica | Valor |
|---|---|
| Nós totais no JSON | **50** |
| Nós funcionais | **49** (50 − 1 Sticky Note) |
| Workflows no JSON | **1** (monolito; não há sub-workflows, `Execute Workflow`, Webhook, Schedule ou Sheets Trigger) |
| Agentes de IA | **5** |
| Modelos LLM (nós `lmChatGoogleGemini`) | **5**, todos `models/gemini-3.5-flash-lite`, mesma credencial `googlePalmApi 1I1UMoUwrVM1UCRx` |
| Nós Code | **16** |
| Nós Google Sheets (regulares) | **13** |
| Google Sheets Tool (ferramenta de agente) | **1** |
| HTTP Request | **2** |
| HTTP Request Tool (ferramenta de agente) | **1** |
| IF | **2** |
| Chat Trigger / Memória / Gmail / Manual Trigger / Sticky Note | **1 cada** |
| Documento Google Sheets | **1 único**: `1SvPX9rqbM103E5Qkw8x4BW4mlaD6od_dT9bU4cTjWTU` (credencial `Google Sheets account 4TIIJF0B7zuVWzzG`) |
| Abas distintas referenciadas | **6**: Rascunhos (2 nós), Briefings (1), Marcas (1), Revisao Tema 3 (6), Grade (1), Grade Tema 3 (3) |

### 1.1 Contagem por tipo de nó

| Tipo | Qtd. |
|---|---|
| `n8n-nodes-base.code` | 16 |
| `n8n-nodes-base.googleSheets` | 13 |
| `@n8n/n8n-nodes-langchain.agent` | 5 |
| `@n8n/n8n-nodes-langchain.lmChatGoogleGemini` | 5 |
| `n8n-nodes-base.if` | 2 |
| `n8n-nodes-base.httpRequest` | 2 |
| `@n8n/n8n-nodes-langchain.chatTrigger` | 1 |
| `@n8n/n8n-nodes-langchain.memoryBufferWindow` | 1 |
| `n8n-nodes-base.googleSheetsTool` | 1 |
| `n8n-nodes-base.httpRequestTool` | 1 |
| `n8n-nodes-base.manualTrigger` | 1 |
| `n8n-nodes-base.stickyNote` | 1 |
| `n8n-nodes-base.gmail` | 1 |
| **Total** | **50** |

## 2. Inventário completo dos 50 nós

Ordem do JSON local. `jsCode` = tamanho do código; System Message = tamanho em caracteres.

| # | Nó | Tipo | Função real (lida no JSON) | Tamanho relevante |
|---|---|---|---|---|
| 00 | Chat | Chat Trigger | Entrada do chat (público, `n8nUserAuth`, título "IRIS \| Contextual Intelligence", msg inicial IRIS). `webhookId 5576f227-…` | — |
| 01 | Aprovação do briefing? | IF | Desvia para aprovação se `/^APROVO\s/i` no `chatInput` | — |
| 02 | Agente de Briefing | Agent | Conversa, coleta briefing, apresenta versão. Ferramentas: Consultar marca + Consultar previsão horária | System Message **5.959 chars / 841 palavras** |
| 03 | Gemini | lmChatGoogleGemini | LLM do Agente de Briefing (`gemini-3.5-flash-lite`) | — |
| 04 | Memória por sessão | memoryBufferWindow | Janela 20, `sessionKey = Chat.sessionId` (customKey) | — |
| 05 | Briefing consolidado? | IF | Detecta briefing pronto por regex no texto livre do agente: `/BRIEFING ESTRATÉGICO/i && /Aguardando aprovação/i` | — |
| 06 | Responder conversa | Code | `return [{json:{output:$json.output}}]` — repassa texto ao chat | 38 chars |
| 07 | Preparar versão | Code | Gera `{sessao, id:'B-'+$execution.id, briefing:$json.output}` | 102 chars |
| 08 | Guardar versão apresentada | Sheets `appendOrUpdate` | Aba **Rascunhos**, match `sessao`, cols `sessao, id, briefing` | — |
| 09 | Apresentar versão | Code | Anexa instrução: "envie APROVO `<id>` latitude longitude, usando as coordenadas do painel" | 171 chars |
| 10 | Ler versão da sessão | Sheets lookup | Aba **Rascunhos**, filtro `sessao = Chat.sessionId` | — |
| 11 | Conferir confirmação | Code | Exige `APROVO <B-nº> <lat> <lon>` exato (regex), confere sessão e faixas lat/lon; senão `throw` | 412 chars |
| 12 | Registrar briefing aprovado | Sheets `appendOrUpdate` | Aba **Briefings**, match `id`, cols `id, briefing, latitude, longitude` | — |
| 13 | Consultar marca | Sheets Tool | Ferramenta do Agente de Briefing. Aba **Marcas**, lookup `marca = $fromAI('marca',…)` | — |
| 14 | Consultar previsão horária | HTTP Tool | Ferramenta do Agente de Briefing. Open-Meteo (ver §4) | — |
| 15 | Gerar duas campanhas fictícias | Manual Trigger | Disparo manual do caminho de teste/demo | — |
| 16 | Campanhas fictícias | Code | Gera 2 campanhas fictícias fixas: "Aurum Teste" (seguro premium) e "Horizonte Teste" (cafeteria) | 314 chars |
| 17 | Montar matriz | Code | Expande briefing/campanhas em matriz de peças (ver §5) | 874 chars |
| 18 | Estrategista | Agent | Recebe matriz JSON; produz estratégia em texto livre (máx. 250 palavras) | System Message **294 chars / 46 palavras** |
| 19 | Gemini Estrategista | lmChatGoogleGemini | LLM do Estrategista | — |
| 20 | Redator | Agent | Recebe matriz + estratégia; retorna JSON `{"variacoes":[{"id","texto"}]}` | System Message **737 chars / 114 palavras** |
| 21 | Gemini Redator | lmChatGoogleGemini | LLM do Redator | — |
| 22 | Medir formatos | Code | Valida JSON do Redator (qtd. exata, ids únicos), conta palavras, calcula `leitura_s` | 645 chars |
| 23 | Revisor | Agent | Recebe medidas; retorna JSON `{"pareceres":[{"id","aceitar","parecer"}]}` | System Message **382 chars / 46 palavras** |
| 24 | Gemini Revisor | lmChatGoogleGemini | LLM do Revisor | — |
| 25 | Aplicar barreira editorial | Code | Junta pareceres às medidas; aplica limites, anti-duplicidade de texto; define `revisao_tecnica` APTA/BLOQUEADA e `decisao` PENDENTE/BLOQUEADA | 1.073 chars |
| 26 | Gravar fila do anunciante | Sheets `appendOrUpdate` | Aba **Revisao Tema 3**, match `id`, **18 colunas** (ver §3) | — |
| 27 | Responder com total | Code | Conta variações gravadas e aptas; responde "Registradas N variações…" | 178 chars |
| 28 | Sticky Note | Sticky Note | Logo IRIS (URL temporária `muse.ai/…`, expira 2026-12-11 segundo README) | — |
| 29 | Ler fila de revisão | Sheets lookup | Aba **Revisao Tema 3**, **leitura integral sem filtro** | — |
| 30 | Selecionar próxima peça | Code | Escolhe próxima peça APTA/PENDENTE com `fim` futuro; trava global (ver §7.1); `destinatario` fixo | 466 chars |
| 31 | Marcar aguardando resposta | Sheets `update` | Aba **Revisao Tema 3**, `id` + `decisao=EM_APROVACAO_EMAIL` | — |
| 32 | Enviar para Ivan e aguardar decisão | Gmail `sendAndWait` | E-mail de aprovação (double), `sendTo` = `destinatario` da peça | — |
| 33 | Revalidar fila antes de gravar | Sheets lookup | Aba **Revisao Tema 3**, **leitura integral sem filtro** (2ª releitura da mesma aba no mesmo trecho) | — |
| 34 | Preparar resultado da decisão | Code | Lê `approved` do Gmail; retorna **só** `{id, decisao, aprovador, aprovado_em}` — descarta demais campos | 586 chars |
| 35 | Registrar decisão na planilha | Sheets `update` | Aba **Revisao Tema 3**, `id, decisao, aprovador, aprovado_em` | — |
| 36 | Conferir decisão e janela | Code | Filtra `APROVADO` + campos obrigatórios + `inicio<fim` (regex ISO) | 325 chars |
| 37 | Preparar grade editorial | Code | Adiciona `status:'PLANEJADO'` a cada item | 72 chars |
| 38 | Salvar grade por peça | Sheets `appendOrUpdate` | Aba **Grade**, match `id`, 8 cols (`id, briefing, contexto, texto, painel, inicio, fim, status`) | — |
| 39 | Ler decisões do anunciante | Sheets lookup | Aba **Revisao Tema 3**, **leitura integral sem filtro** (3ª releitura da mesma aba) | — |
| 40 | Atualizar previsão do circuito | HTTP Request | Open-Meteo (ver §4) | — |
| 41 | Ler grade anterior | Sheets lookup | Aba **Grade Tema 3**, **leitura integral sem filtro** | — |
| 42 | Cruzar previsão e autorização | Code | Cruza decisões APROVADO com previsão horária; classifica CHUVA/SEM_CHUVA; gera `roteiro_video`; marca resto SUSPENSO | 1.454 chars |
| 43 | Gravar grade editorial | Sheets `appendOrUpdate` | Aba **Grade Tema 3**, match `id`, 14 cols (inclui `roteiro_video`) | — |
| 44 | Ler grade aprovada | Sheets lookup | Aba **Grade Tema 3**, **leitura integral sem filtro** (2ª leitura da mesma aba) | — |
| 45 | Selecionar ID aprovado | Code | `const id=''` fixo → **sempre lança erro** pedindo ID manual (ver §7.5) | 452 chars |
| 46 | Diretor de vídeo | Agent | Recebe ambiente/clima/texto/roteiro; cria prompt audiovisual 10 s 16:9 | System Message **323 chars / 51 palavras** |
| 47 | Gerar vídeo com Gemini Omni Flash | HTTP Request | POST `generativelanguage.googleapis.com/v1beta/interactions`, `gemini-omni-1.2-flash`, vídeo 10 s 16:9 720p, timeout 240 s | — |
| 48 | Entregar MP4 privado | Code | Extrai vídeo base64 da resposta e devolve binário `context-ai-demo-10s.mp4` | 446 chars |
| 49 | Gemini Diretor | lmChatGoogleGemini | LLM do Diretor de vídeo | — |

### 2.1 Ferramentas por agente (verificado nas conexões `ai_tool`)

| Agente | Ferramentas ligadas | Observação |
|---|---|---|
| Agente de Briefing | **2**: Consultar marca (Sheets Tool), Consultar previsão horária (HTTP Tool) | O prompt cita ainda "Recuperar campanhas anteriores", "Consultar a grade contextual" e "Encaminhar o briefing aos demais agentes" — **nenhuma dessas ferramentas existe** no JSON |
| Estrategista | **0** (só o LLM) | Texto livre, sem ferramentas |
| Redator | **0** (só o LLM) | Recebe matriz + estratégia por `JSON.stringify` |
| Revisor | **0** (só o LLM) | Recebe medidas por `JSON.stringify` |
| Diretor de vídeo | **0** (só o LLM) | Inacessível na prática (nó 45 sempre falha antes) |

### 2.2 Cadeia de execução (conexões `main`)

Uma única cadeia linear, sem ramificação real de workflows:

```
Chat → Aprovação do briefing? → (APROVO) Ler versão → Conferir confirmação
  → Registrar briefing aprovado → Montar matriz → Estrategista → Redator
  → Medir formatos → Revisor → Aplicar barreira → Gravar fila
  → fan-out: Responder com total (terminal) + Ler fila de revisão
  → Selecionar próxima peça → Marcar aguardando → Gmail sendAndWait
  → Revalidar fila → Preparar resultado → Registrar decisão
  → Conferir decisão e janela → Preparar grade → Salvar grade (Grade)
  → Ler decisões → Atualizar previsão → Ler grade anterior
  → Cruzar previsão → Gravar grade (Grade Tema 3) → Ler grade aprovada
  → Selecionar ID aprovado → Diretor de vídeo → Gerar vídeo → Entregar MP4
```

Ramo alternativo: `Aprovação do briefing?` (falso) → Agente de Briefing → `Briefing consolidado?`
→ (verdadeiro) Preparar versão → Guardar versão → Apresentar versão (terminal);
→ (falso) Responder conversa (terminal).
Entrada paralela: `Manual Trigger → Campanhas fictícias → Montar matriz` (caminho demo).

**Consequência estrutural:** tudo — chat, aprovação por e-mail (que pode levar horas/dias com
`sendAndWait`) e vídeo — corre dentro de **uma única execução** iniciada pelo Chat Trigger.
Não há isolamento de falhas nem reexecução parcial por etapa.

## 3. Google Sheets — detalhe por nó

Documento único `1SvPX9rqbM103E5Qkw8x4BW4mlaD6od_dT9bU4cTjWTU`. ⚠️ **CONFIRMAR LIVE:** os cabeçalhos
reais das abas não constam no JSON — só as colunas mapeadas em cada nó (abaixo). Não foi possível
verificar nomes de colunas não mapeadas, linhas existentes ou dados da aba Marcas.

| Nó | Aba | Operação | Colunas mapeadas / filtro |
|---|---|---|---|
| Guardar versão apresentada | Rascunhos | appendOrUpdate (match `sessao`) | `sessao, id, briefing` |
| Ler versão da sessão | Rascunhos | lookup | filtro `sessao = Chat.sessionId` |
| Registrar briefing aprovado | Briefings | appendOrUpdate (match `id`) | `id, briefing, latitude, longitude` |
| Consultar marca | Marcas | lookup (tool) | filtro `marca = $fromAI('marca')` |
| Gravar fila do anunciante | Revisao Tema 3 | appendOrUpdate (match `id`) | `id, campanha, painel, ambiente, inicio, fim, clima, palavras, max_palavras, leitura_s, duracao_s, texto, parecer, revisao_tecnica, decisao, aprovador, aprovado_em, contexto` (18) |
| Ler fila de revisão | Revisao Tema 3 | lookup | **sem filtro — lê a aba inteira** |
| Marcar aguardando resposta | Revisao Tema 3 | update (match `id`) | `id, decisao` |
| Revalidar fila antes de gravar | Revisao Tema 3 | lookup | **sem filtro — lê a aba inteira** |
| Registrar decisão na planilha | Revisao Tema 3 | update (match `id`) | `id, decisao, aprovador, aprovado_em` |
| Salvar grade por peça | Grade | appendOrUpdate (match `id`) | `id, briefing, contexto, texto, painel, inicio, fim, status` (8) |
| Ler decisões do anunciante | Revisao Tema 3 | lookup | **sem filtro — lê a aba inteira** |
| Ler grade anterior | Grade Tema 3 | lookup | **sem filtro — lê a aba inteira** |
| Gravar grade editorial | Grade Tema 3 | appendOrUpdate (match `id`) | `id, campanha, painel, ambiente, inicio, fim, clima, texto, decisao, aprovador, aprovado_em, contexto, status, roteiro_video` (14) |
| Ler grade aprovada | Grade Tema 3 | lookup | **sem filtro — lê a aba inteira** |

**Leituras integrais (sem filtro): 5** — Ler fila, Revalidar fila, Ler decisões, Ler grade anterior,
Ler grade aprovada — além de 1 leitura filtrada por sessão (Rascunhos) e 1 por marca (Marcas).
A aba **Revisao Tema 3 é lida integralmente 3 vezes** na mesma execução (nós 29, 33, 39).

## 4. HTTP — detalhe

| Nó | Tipo | URL / método | Parâmetros |
|---|---|---|---|
| Consultar previsão horária | HTTP Tool (agente) | `GET https://api.open-meteo.com/v1/forecast` | `latitude=-23.5505`, `longitude=-46.6333`, `hourly=precipitation_probability,precipitation,weather_code`, `timezone=America/Sao_Paulo`, `forecast_days=7`, timeout 15 s |
| Atualizar previsão do circuito | HTTP Request | `GET https://api.open-meteo.com/v1/forecast` | **Idêntico ao anterior** (mesmos 5 parâmetros, timeout 15 s) |
| Gerar vídeo com Gemini Omni Flash | HTTP Request | `POST https://generativelanguage.googleapis.com/v1beta/interactions` | body `{model:'gemini-omni-1.2-flash', input, response_format:{type:'video', duration:'10s', aspect_ratio:'16:9', resolution:'720p'}}`, auth `googlePalmApi`, timeout 240 s |

**Lacunas climáticas verificadas:**
- Nenhuma das duas chamadas Open-Meteo pede **`temperature_2m`** nem **`current`** — portanto
  **classificação calor (≥30 °C) / frio (≤15 °C) é impossível** com a configuração atual.
- O clima **nunca é consultado antes da redação**: a única chamada no caminho criativo é a do
  nó 40, *após* a aprovação humana, apenas para validar CHUVA/SEM_CHUVA na grade.
  O Redator escreve às cegas quanto ao clima real; `Montar matriz` gera as duas variantes
  CHUVA e SEM_CHUVA para cada slot, independentemente do clima.
- As duas chamadas Open-Meteo são **duplicadas** (mesma URL, mesmos parâmetros); uma é
  ferramenta do agente de briefing, a outra é nó avulso no fim da cadeia.

## 5. Matriz criativa atual (nó Montar matriz)

- Painéis fixos no código: `SP-SHOP-01` Shopping (12 palavras máx., 8 s),
  `SP-METRO-01` Metrô (8 palavras, 5 s), `SP-VAREJO-01` Varejo (10 palavras, 6 s).
- Horários fixos: **09:00 e 17:00**, dia seguinte (`$now + 1 dia`, fuso `America/Sao_Paulo`).
- Climas: **CHUVA e SEM_CHUVA** (ambos, sempre).
- Total: **3 painéis × 2 horários × 2 climas = 12 peças por campanha**;
  caminho demo (2 campanhas fictícias) = **24 peças em 1 execução**.
- IDs embutem `$execution.id` (ex.: `B-<execution.id>-<…>-SP-SHOP-01-9-CHUVA`): instáveis entre
  reexecuções e longos; o ID do briefing (`B-` + execution id) é gerado em Preparar versão.
- **Divergência verificada:** os limites de palavras do prompt do Redator (metrô 7, varejo 9,
  shopping 10) são **mais restritivos** que os `max_palavras` da matriz (metrô 8, varejo 10,
  shopping 12). A barreira editorial valida contra a matriz, não contra o prompt — ou seja,
  há dois limites diferentes para a mesma regra.

## 6. Prompts (System Messages) — tamanhos verificados no JSON

| Agente | Caracteres | Palavras | Observação |
|---|---|---|---|
| Agente de Briefing | **5.959** | 841 | 9 seções; cita ferramentas inexistentes (§2.1); inclui apresentação do briefing em 16 campos e mensagem inicial |
| Estrategista | 294 | 46 | Texto livre, máx. 250 palavras |
| Redator | 737 | 114 | JSON de saída; regras de horário ("manhã"/"tarde") e de clima por linha |
| Revisor | 382 | 46 | JSON de pareceres |
| Diretor de vídeo | 323 | 51 | Prompt audiovisual 10 s |
| **Total 5 agentes** | **7.695** | **1.098** | |
| Total dos 3 agentes mantidos no Lean (Briefing+Redator+Revisor) | 7.078 | 1.001 | Base de comparação do DESIGN-LEAN.md |

O texto integral está em `prompts-agentes.md` (fonte local; o System Message do Briefing no JSON
contém as seções "Segurança e clima" e "Identidade no chat"/IRIS, confirmadas por busca no JSON).

## 7. Duplicações concretas e falhas prováveis

### 7.1 Top 5 duplicações

1. **Três abas para a mesma peça + uma quarta de rascunho (6 nós Sheets só de grade/fila).**
   A peça vive simultaneamente em `Revisao Tema 3` (18 cols), `Grade` (8 cols) e
   `Grade Tema 3` (14 cols), com os mesmos campos (`id, painel, inicio, fim, texto, decisao,
   aprovador, contexto, status`) copiados entre elas por 3 nós de gravação
   (Gravar fila, Salvar grade por peça, Gravar grade editorial) e 5 leituras integrais.
   Qualquer divergência entre abas é invisível — não há reconciliação.
2. **Validação "peça apta + aprovada + janela válida" repetida em 5 nós.**
   `revisao_tecnica==='APTA'` é checado em Selecionar próxima peça, Preparar resultado,
   Cruzar previsão e autorização e Selecionar ID aprovado; `decisao==='APROVADO'` em
   Conferir decisão, Cruzar previsão e Selecionar ID; validade de `inicio/fim` em Selecionar
   próxima, Conferir decisão (regex ISO), Cruzar previsão e Selecionar ID. Mesma regra,
   4–5 implementações diferentes, que podem divergir (e divergem — ver §7.3).
3. **Leitura integral da aba `Revisao Tema 3` três vezes na mesma execução** (Ler fila,
   Revalidar fila, Ler decisões) + duas leituras integrais de `Grade Tema 3`
   (Ler grade anterior, Ler grade aprovada). Custo e latência de Sheets multiplicados sem
   necessidade: os dados já estavam em memória nos nós anteriores.
4. **Duas chamadas Open-Meteo idênticas** (§4) — uma como ferramenta do agente de briefing,
   outra como nó avulso — e nenhuma delas alimenta a redação.
5. **Dois estágios de "grade" + dois nós de preparação quase vazios.**
   `Conferir decisão e janela` → `Preparar grade editorial` (só adiciona `status:'PLANEJADO'`,
   72 chars) → `Salvar grade por peça` (aba Grade) → … → `Cruzar previsão` →
   `Gravar grade editorial` (aba Grade Tema 3). A grade é escrita duas vezes, em abas
   diferentes, com esquemas diferentes, no mesmo fluxo.

### 7.2 Outras duplicações / redundâncias

| # | Duplicação | Nós envolvidos |
|---|---|---|
| 6 | Dois registros de briefing: rascunho (`Rascunhos`: sessao/id/briefing) e aprovado (`Briefings`: id/briefing/lat/lon) — sem `sessao`, `versao`, `marca`, `status` ou `aprovado_em` em nenhum dos dois | Guardar versão × Registrar briefing |
| 7 | Apresentação da versão em 3 nós (`Preparar versão` + `Guardar versão` + `Apresentar versão`) para o que é 1 gravação + 1 resposta de chat | 07, 08, 09 |
| 8 | Estrategista como agente LLM separado cuja única saída (texto livre ≤250 palavras) é repassada ao Redator — e o Redator relê a matriz inteira de `Montar matriz` por referência direta, ignorando o que o Estrategista acrescentou de estruturado (nada é estruturado) | 18, 20 |
| 9 | `Medir formatos` e `Aplicar barreira editorial` validam o mesmo conjunto de medidas em sequência (contagem de palavras, limites, duplicidade) com lógicas que se sobrepõem parcialmente | 22, 25 |
| 10 | `Responder conversa` (38 chars) e `Responder com total` (178 chars) são dois nós Code cuja única função é devolver `$json.output` / contar itens — trabalho que o Chat Trigger / Execute Workflow já devolve | 06, 27 |
| 11 | Caminho demo (`Manual Trigger` + `Campanhas fictícias` com 2 marcas fictícias fixas) embutido no workflow de produção, alimentando a mesma matriz | 15, 16 |
| 12 | Regra de limite de palavras em dois lugares divergentes (prompt do Redator × `max_palavras` da matriz) | §5 |

### 7.3 Falhas prováveis (evidência no JSON local; comportamento live não testado aqui)

| # | Falha | Evidência no JSON | Impacto |
|---|---|---|---|
| F1 | **Aprovação "APROVO" simples é aceita pelo IF e depois rejeitada.** O IF `Aprovação do briefing?` casa `/^APROVO\s/i` (bare APROVO passa), mas `Conferir confirmação` exige `APROVO <B-nº> <lat> <lon>` e dá `throw 'Confira o ID da versão atual e as coordenadas do painel.'`. `Apresentar versão` ainda instrui o usuário a enviar ID + coordenadas | Nós 01, 09, 11 | Usuário que segue a instrução natural ("APROVO") cai em erro; o fluxo só funciona com o formato antigo |
| F2 | **Trava global de aprovação.** `Selecionar próxima peça`: `if(rows.some(r=>r.decisao==='EM_APROVACAO_EMAIL')) return [];` — uma única linha travada bloqueia a seleção de todas as peças | Nó 30 | "No item to return was found" mesmo havendo peças PENDENTE/APTA |
| F3 | **Decisão aprovada perde os campos da peça.** `Preparar resultado da decisão` retorna só `{id, decisao, aprovador, aprovado_em}`; `Conferir decisão e janela` exige `texto, painel, inicio, fim` no item recebido → 0 itens passam | Nós 34, 36 | Peça aprovada por e-mail não chega à grade |
| F4 | **Detecção de briefing consolidado por regex em texto livre.** `Briefing consolidado?` depende de o agente escrever literalmente "BRIEFING ESTRATÉGICO" + "Aguardando aprovação" | Nó 05 | Se o agente variar a redação, o briefing nunca é registrado/apresentado como versão; se escrever as frases numa conversa comum, registra cedo demais |
| F5 | **Caminho de vídeo inalcançável sem edição manual.** `Selecionar ID aprovado` tem `const id=''` fixo e sempre lança erro | Nó 45 | Diretor de vídeo + geração de vídeo nunca executam |
| F6 | **Sem nova tentativa do Revisor.** Peça reprovada vira `BLOQUEADA` terminal; não há loop de correção (o Redator nunca é chamado de novo) | Nós 23, 25 | Retrabalho 100% manual |
| F7 | **Clima contrafactual.** Matriz gera CHUVA e SEM_CHUVA para cada slot sem consultar o clima; metade das peças nasce para um clima que pode não ocorrer; o clima real só é checado depois da aprovação | Nós 17, 40, 42 | Desperdício de ~50% das chamadas de Redator/Revisor; risco de peça de chuva veiculada no seco e vice-versa (a grade tenta corrigir depois, descartando peças) |
| F8 | **IDs instáveis.** `B-` + `$execution.id` e IDs de peça com `$execution.id` embutido mudam a cada execução; reexecução gera novas identidades para o mesmo briefing | Nós 07, 17 | Duplicidade lógica (mesma peça, IDs diferentes) e rastreabilidade fraca |
| F9 | **Gmail `sendAndWait` dentro da execução do chat.** A execução iniciada pelo Chat Trigger fica suspensa aguardando o e-mail (horas/dias), junto com todo o histórico | Nó 32 | Timeout de execução, execuções presas, impossibilidade de reexecutar só a etapa de aprovação |
| F10 | **Sem prevenção de duplicidade na grade.** `Salvar grade por peça` e `Gravar grade editorial` usam `appendOrUpdate` por `id`, mas `Cruzar previsão` gera chave própria (`campanha|painel|inicio`) e pode inserir a mesma peça com `id` diferente | Nós 38, 42, 43 | Registros duplicados na grade |
| F11 | **Destinatário único fixo no JSON local.** `Selecionar próxima peça` define `destinatario:'i.pm.ivan2@gmail.com'` (um só e-mail) | Nó 30 | ⚠️ CONFIRMAR LIVE: a memória do projeto indica 3 aprovadores incluídos depois — o JSON local não os contém |
| F12 | **Sem tratamento de falha da API de clima.** `Cruzar previsão` dá `throw 'Previsão horária ausente.'` se o `hourly` vier vazio; não há fallback institucional nem bloqueio explícito | Nó 42 | Falha de API derruba a grade inteira em vez de degradar com segurança |

### 7.4 O que o JSON **não** contém (ausências verificadas)

- Nenhum nó `Execute Workflow`, `Webhook`, `Schedule Trigger` ou `Google Sheets Trigger`.
- Nenhum `Structured Output Parser` / `Basic LLM Chain` (a saída estruturada é feita por
  `JSON.parse` manual dentro de Code, com regex para remover blocos markdown).
- Nenhum controle de versão de briefing além de `id` (não há coluna `versao`, `status`,
  `sessao` na aba Briefings).
- Nenhuma validação de campos obrigatórios do briefing antes de registrar (só
  `campanhas.some(c=>!c.nome||!c.briefing)` em Montar matriz).
- Nenhum nó de tratamento de erro (`Error Trigger`, `Stop and Error` configurado, `try/catch`).

## 8. O que é do JSON local e o que precisa de confirmação live ⚠️

**Do JSON local (verificado acima):** tudo nas §1–§7, inclusive F1, F2, F3, F5, F11 (destinatário
único) e o estado `active:false` do snapshot.

**Precisa de confirmação live (não consta do JSON local — consta apenas da memória/histórico
do projeto, sem verificação nesta análise):**

| Item | O que a memória do projeto afirma | O que o JSON local mostra |
|---|---|---|
| Fix APROVO simples | Publicado 2026-12-09 19:03, versão `034a669e`: APROVO bare aceito, coordenadas default São Paulo | JSON ainda exige `APROVO B-<nº> lat lon` (F1) |
| Remoção da trava global | Publicado 2026-12-09 19:23, versão `5450a3d4` | JSON ainda tem a trava global (F2) |
| Preservação dos campos da decisão | Publicado 2026-12-09 19:42, versão `ad49bb04`: `Preparar resultado` preserva `texto/painel/inicio/fim` | JSON ainda descarta os campos (F3) |
| 3 aprovadores | Incluídos 2026-12-09 19:53, versão `17810e70`: `i.pm.ivan2@gmail.com, nunes.jess.f@gmail.com, siadsant@gmail.com` | JSON tem só `i.pm.ivan2@gmail.com` (F11) |
| Execução de teste 2026-12-09 ~19:29 | "Briefing aprovado com sucesso!" (AUREON) após o fix da trava | Não verificável no JSON |
| Versão ativa / publicada | Workflow publicado em produção no n8n Cloud | JSON local: `active:false`, `versionId c7c2f00a-…` — snapshot pode estar desatualizado |
| Cabeçalhos reais das abas | — | JSON só traz colunas mapeadas; cabeçalhos completos e dados existentes não verificados |
| Logo IRIS no chat | CSS publicado; logo não renderizou no navegador de teste | Sticky Note aponta URL temporária `muse.ai/…` (expira 2026-12-11) |
| Os 10 workflows originais | Preservados intactos | Não verificável no JSON (só há 1 workflow neste arquivo) |

**Conclusão da análise:** o JSON local descreve um monolito de 50 nós que já não reflete os
fixes aplicados live em 2026-12-09 à noite. Antes de construir o Lean MVP, confirmar no n8n
live qual `versionId` está ativo e se F1/F2/F3/F11 já estão resolvidos lá — caso estejam,
o Lean deve partir do JSON **live**, não deste snapshot.

## 9. Tabela de nós removíveis / fundíveis (base do Lean MVP)

Legenda: **Remover** = sai do MVP; **Fundir** = função absorvida por outro nó; **Manter** = fica,
eventualmente com ajuste; **Novo** = não existe hoje.

| Nós atuais | Decisão | Justificativa |
|---|---|---|
| Estrategista + Gemini Estrategista (2) | **Remover** | Agente LLM extra cuja saída é texto livre não estruturado; a estratégia (tom, limites, clima) passa a ser regra determinística + campos do briefing entregues direto ao Redator. Economiza 1 chamada LLM por briefing. Pipeline multiagente preservado com 3 agentes (Briefing, Redator, Revisor) |
| Diretor de vídeo + Gemini Diretor + Gerar vídeo HTTP + Entregar MP4 + Selecionar ID aprovado (5) | **Remover** | Fora do MVP por definição (§9 do briefing: sem geração automática de vídeos). O nó 45 ainda torna o caminho inalcançável (F5) |
| Gerar duas campanhas fictícias + Campanhas fictícias (2) | **Remover** | Caminho demo com marcas fictícias fixas dentro do workflow de produção; testes passam a usar registros de teste nas abas (Briefings/Grade Contextual) |
| Consultar previsão horária — HTTP Tool (1) | **Remover** | Clima sai do agente de briefing; passa a ser 1 HTTP Request determinístico no Workflow 02, antes da redação |
| Revalidar fila antes de gravar (1) | **Remover** | 2ª leitura integral de `Revisao Tema 3`; a validação de concorrência passa a ser feita com os dados já em memória + `update` por `id` |
| Ler decisões do anunciante (1) | **Remover** | 3ª leitura integral da mesma aba; o Workflow 03 lê a aba única `Grade Contextual` uma vez |
| Ler grade anterior + Ler grade aprovada (2) | **Remover** | Leituras integrais duplicadas de `Grade Tema 3`; grade única elimina a necessidade |
| Salvar grade por peça (1) | **Remover** | 2ª escrita de grade (aba `Grade`); grade única `Grade Contextual` |
| Sticky Note (1) | **Remover** | Não funcional; URL do logo temporária e expirada |
| Responder conversa (1) | **Remover** | Repasse trivial de `$json.output`; o Chat Trigger devolve a saída do agente |
| Responder com total (1) | **Remover** | Contador de fim de cadeia; a resposta ao usuário passa a ser o output do Workflow 02 |
| **Subtotal removido** | **18 nós** | |
| Preparar versão + Guardar versão + Apresentar versão (3) | **Fundir → 0 nós novos** | Funções absorvidas por `Extrair briefing estruturado` (Code, novo) + `Registrar briefing` (Sheets, mantido, agora com `status`) + texto do próprio agente |
| Montar matriz + Cruzar previsão e autorização (2) | **Fundir → 1 Code** | "Classificar contexto + montar peças": 1 classificação determinística com clima real + 1 montagem de peças (3 peças, não 12) |
| Conferir decisão e janela + Preparar grade editorial (2) | **Fundir → 1 Code** | "Conferir decisão e grade": valida e define `status` num só passo |
| **Subtotal fusões** | **7 nós → 2 nós (saldo −5)** | Ver reconciliação na §10 |
| Medir formatos, Aplicar barreira editorial | **Manter** (renomear) | Validação determinística de formato e aplicação do parecer continuam necessárias; não podem ser fundidos entre si porque o Revisor fica entre eles |
| Demais 25 nós | **Manter** (com ajustes: F1, F2, F3, F11, limites unificados, 1 aba de grade) | Ver DESIGN-LEAN.md |

## 10. Reconciliação da contagem (para o DESIGN-LEAN.md)

Contagem direta, sem dupla contagem:

| Passo | Conta |
|---|---|
| Partida (JSON local) | 50 nós |
| Removidos (§9, soma das linhas "Remover": 2+5+2+1+1+1+2+1+1+1+1) | −18 → 32 |
| Fusões (§9: 7 nós → 2 nós) | −5 → 27 |
| Após limpeza | **27 nós = 25 mantidos + 2 fundidos** |
| Novos no Lean | +6 — `Execute Workflow Trigger` (W02), `Execute Workflow` W01→W02, `Execute Workflow Trigger` (W03), `Execute Workflow` W02→W03, `IF Tentar novamente?` (W02), `Extrair briefing estruturado` (Code, W01) |
| **Total Lean** | **27 + 6 = 33 nós** (W01 12 + W02 12 + W03 9) |
| Redução total | (50−33)/50 = **34,0%** |
| Redução de nós funcionais | (49−33)/49 = **32,7%** |
