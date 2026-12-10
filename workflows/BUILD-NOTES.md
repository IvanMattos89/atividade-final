# CONTEXT.AI 2.0 — Lean MVP — BUILD-NOTES

Data do build: 2026-12-09. Base: JSON local do Fluxo Único + inventário live 2026-12-09 20:37.
Originais intactos: nenhum workflow original foi alterado, apagado ou desativado neste build (só arquivos locais).

## Contagem final (verificada por script, 2026-12-09)

| Workflow | Nós funcionais | Canvas (incl. Sticky) |
|---|---|---|
| W01 Briefing Estratégico | 12 | 13 |
| W02 Pipeline Criativo Contextual | 11 | 12 |
| W03 Aprovação e Grade Contextual | 7 | 8 |
| **Total** | **30** | **33** |

- Original live: **49 nós funcionais** (+1 Sticky Note) no Fluxo Único — redução **38,8%** (49 → 30).
- Original no JSON local: 50 itens (49 + nota) — redução 40,0% sobre esse número.
- Alvo inicial era 33, depois ≤28: o piso real da lista de nós obrigatórios é 30. Cada nó restante cobre um requisito acadêmico ou uma persistência — cortar mais exigiria remover memória, consulta à marca, registro ou um agente.
- Prompts: Briefing 1.626 chars (-73% vs 5.959); Redator 931; Revisor 1.087 (maiores que o DESIGN 831/771 por causa do controle de retry por campo `tentativa` e da contagem de palavras no Revisor). Total agentes Lean ~3.644 vs 7.695 no original (-53%).

## Arquivos

- `01-briefing-estrategico.json` — CONTEXT.AI 2.0 — W01 Briefing Estratégico (active:false)
- `02-pipeline-criativo.json` — CONTEXT.AI 2.0 — W02 Pipeline Criativo Contextual (active:false)
- `03-aprovacao-grade.json` — CONTEXT.AI 2.0 — W03 Aprovação e Grade Contextual (active:false)
- `build_w01.py` — script de build do W01 (artefato intermediário)

## O que foi removido / fundido

Removidos: Estrategista (regras dobradas no Redator + Classificar), Diretor de vídeo + HTTP vídeo + Entregar MP4 (vídeo fora do MVP; nó original tinha id='' vazio), demo Manual Trigger + Campanhas fictícias, Grade por previsão, 2ª grade (Grade Tema 3) e Revisao Tema 3 como escrita, 2ª chamada Open-Meteo idêntica, leituras integrais repetidas da mesma aba.
Fundidos: Extrair briefing → saída estruturada JSON do agente + validação dentro de Preparar versão; Responder/Apresentar versão → saída do último nó (o Chat Trigger responde com ela); Medir formatos → dentro de Aplicar parecer; IF de retry → 2ª saída de Aplicar parecer; Preparar resultado + Conferir decisão e janela + Atualizar grade → 1 Code no W03; Conferir confirmação mantém APROVO puro com default SP.

## Desvios do DESIGN (intencionais, registrados)

1. W01: ordem invertida no ramo de rascunho — Agente → Guardar → Preparar (o último nó precisa ser o Code, senão o chat exibe o JSON cru da planilha).
2. W01: Registrar briefing mantém as 4 colunas originais de Briefings (id, briefing, latitude, longitude); as 13 colunas do DESIGN exigem criar os cabeçalhos na planilha antes de usar.
3. W02: contexto classificado por slot (09h e 17h separadamente), não um único contexto para as 6 peças — mais fiel ao clima real de cada horário.
4. W02: no retry, o Redator regenera as 6 peças (não só as bloqueadas); a saída 0 fica vazia na 1ª passagem com bloqueio — evita perder as APTA sem nó extra de merge.
5. W03: releitura de revalidação da linha (Revalidar fila) removida — a decisão confia na peça original + resposta do Gmail, sem reconferir o estado da linha.
6. W03: 1 peça por execução (o sendAndWait suspende até a resposta); próximas peças exigem novo disparo do W03.

## Regras profissionais aplicadas

Nomes `[W0x] Verbo + objeto`; 1 Sticky Note por seção; 1 responsabilidade por nó; nenhuma validação duplicada; leitura de Sheets por chave (id/sessao); defaults seguros explícitos (SP -23.5505/-46.6333, INSTITUCIONAL em falha de clima); idempotência por id único (Append or Update com chave); erro claro em português em cada Code que pode falhar.

## Setup obrigatório antes do 1º teste (na importação)

1. Criar a aba `Grade Contextual` na planilha 1SvPX9rqbM103E5Qkw8x4BW4mlaD6od_dT9bU4cTjWTU com os 24 cabeçalhos do DESIGN §6.3, nesta ordem: id, briefing_id, campanha, painel, ambiente, inicio, fim, clima, clima_fonte, temperatura_c, precipitacao_mm, probabilidade_chuva, codigo_wmo, palavras, max_palavras, leitura_s, duracao_s, texto, parecer, revisao_tecnica, decisao, aprovador, aprovado_em, status.
2. Importar os 3 JSONs como workflows NOVOS (não importar por cima do Fluxo Único nem dos originais), manter inativos até o teste.
3. Ligar os Execute Workflow: W01 → W02 real e W02 → W03 real (hoje com placeholders TO_BE_LINKED_AFTER_IMPORT_W02 / _W03).
4. O Chat Trigger do W01 terá uma webhook URL nova — a do Fluxo Único não se transfere.
5. Credenciais copiadas do merged: Google Sheets account, Gmail account, Google Gemini(PaLM) Api account — confirmar na importação que o n8n as reconheceu.

## Não testado

Nenhum teste ao vivo foi executado neste build (sem acesso ao n8n nesta etapa). Pendentes os 15 testes do briefing: conversa, marca, memória, briefing, alteração, APROVO, registro, clima real, criativo, revisão, aprovação humana, grade, duplicidade, falha de API, bloqueio de não-aprovadas.

## Correção pós-teste 2026-12-09 21:04 (execuções W01 #101 / W02 #102)

Teste do chat Lean: briefing AUREON apresentado corretamente, APROVO enviado, erro 'Error in workflow' — 'briefing_id ausente no handoff do W01. [line 5]'.
Causa 1: no W01, '[W01] Registrar briefing aprovado' tinha os 4 valores de coluna como texto literal ('{{ $json.id }}' sem o prefixo '=') em vez de Expression — gravou literais na planilha e repassou item corrompido. Corrigido nos JSONs locais e no n8n para '={{ $json.id }}' etc.
Causa 2: contrato — W01 envia 'id', W02 exigia 'briefing_id'. Corrigido: W02 aceita 'id' como alias (filtro de Ler briefing, validação de Classificar) e latitude/longitude do clima agora usam Number(...) com fallback -23.5505/-46.6333 (uma string literal não gera mais HTTP 400).
A aba Grade Contextual NÃO era a causa — Redator/Revisor/Gravar Grade nunca chegaram a executar nessa execução.

## Correção 2 — pós-reteste 2026-12-09 21:17 (execuções W01 #105 / W02 #102→#106)

Reteste: briefing B-104 com headline de chuva, APROVO, erro NOVO 'Code doesn't return items properly' no [W02] Aplicar parecer. Avanço verificado: handoff com valores reais, briefing B-104 encontrado (linha 8), clima real (20,4 °C, precip 0,93 mm, código 81 chuva; 10/dez 09h INSTITUCIONAL, 17h CHUVA), 6 peças, Redator gerou 6 variações (CHUVA com 'Choveu. Seu luxo segue protegido.'), Revisor aprovou as 6.
Causa: Aplicar parecer retornava formato de 2 saídas (return [[],...] / return [linhas,[]]) com só 1 saída no canvas; e contava headline+texto+cta contra limites 7/9/10 — impossível (headline 5 + texto 5 + CTA 3 = 13 > 10), bloqueando as 6, enquanto o Revisor aprovava. IDs das peças sem prefixo do briefing porque o objeto briefing usava handoff.briefing_id vazio em vez do alias briefingId.
Correção (JSONs locais + n8n): Aplicar parecer agora retorna só 'return linhas;' (saída única, sem loop de retry; bloqueadas vão para REVISAO_HUMANA), conta só o texto (headline ≤6, CTA ≤4 como verificações separadas), prompts de Redator/Revisor alinhados a essa contagem, Classificar usa briefingId no objeto briefing (IDs com prefixo B-xxx). Republicar só o W02.

## Aba Grade Contextual criada — 2026-12-09 21:48–21:55

Login Google destravado com 'Toque em Sim' + número 62 no Xiaomi 11T Pro do Ivan. Aba criada na planilha 1SvPX9rqbM103E5Qkw8x4BW4mlaD6od_dT9bU4cTjWTU com os 24 cabeçalhos do DESIGN §6.3 na linha 1, conferidos célula por célula; nenhuma outra linha preenchida, abas existentes intactas.

## Correção 3 — pós-reteste 2026-12-09 21:57 (W02 #115, briefing B-113)

Reteste 3 (21:31, W02 #110, B-108): correção 2 funcionou — Redator, Revisor e Aplicar parecer passaram; falha em [W02] Gravar Grade Contextual: 'Sheet with name Grade Contextual not found' (aba ainda não existia). Reteste 4 (21:57, W02 #115, B-113): erro NOVO no mesmo nó — 'Column names were updated after the node's setup — Refresh the columns list in the Column to Match On parameter. Missing columns: contexto, headline, cta, fonte_clima, tentativas'. A entrada do nó tem 27 colunas e contém as 5; a aba criada tinha só 24 cabeçalhos.
Correção (planilha + n8n + JSONs locais): 5 cabeçalhos adicionados ao final da linha 1 (Y=contexto, Z=headline, AA=cta, AB=fonte_clima, AC=tentativas; aba com 29 cabeçalhos), lista de colunas do nó atualizada (Refresh), 28 colunas mapeadas — 26 com expressão, incluindo leitura_s e duracao_s (adicionadas também aos JSONs locais); clima e codigo_wmo mapeadas com valor vazio e clima_fonte sem mapeamento no n8n live (diferença live-only, não refletida nos JSONs locais); 'tentativa' (singular) da entrada sem cabeçalho nem mapeamento. W02 republicado versão 80544ec1.

## Correção 4 — pós-reteste 2026-12-09 22:16 (W03 #124, briefing B-121)

Reteste 5: correção 3 funcionou — Gravar Grade Contextual gravou 6 peças (B-121). Erro NOVO no W03 #124: [W03] Enviar e aguardar decisão — 'Invalid email address: The email address i.pm.ivan2@gmail.com, nunes.jess.f@gmail.com, siadsant@gmail.com in the To field isn't valid or contains multiple addresses. Please provide only a single email address.' Nenhum e-mail enviado; peça B-121-SP-METRO-01-9-INSTITUCIONAL ficou EM_APROVACAO_EMAIL sem e-mail (linha travada).
Correção (planilha + n8n + JSONs locais): To fixo em i.pm.ivan2@gmail.com (a operação Send and Wait não tem campo Cc, então nunes.jess.f@gmail.com e siadsant@gmail.com NÃO recebem o e-mail de aprovação por enquanto); peças B-117 e B-121 destravadas (EM_APROVACAO_EMAIL → PENDENTE); grade conferida: 12 linhas, sem duplicados, sem coluna destinatario (os 3 e-mails vêm fixos do código de [W03] Selecionar próxima peça). W03 republicado versão 39eda4a8. Em aberto: salto de 36 para 72 itens lidos pelo W03 entre as execuções #120 e #124, não explicado pela planilha (só 12 linhas). Reteste end-to-end pendente.

## Gestão de planilhas pelo chat + regra de escopo — 2026-12-10

Pedido do Ivan: permitir editar, excluir e incluir informações nas planilhas pelo chat, pedindo para a IRIS. Reconhecimento prévio (navegador, só leitura): o Google Sheets Tool tem 8 operações — Append, Append or Update, Update, Clear, Create, Delete (aba), Delete Rows or Columns e Get Row(s). Não existe "excluir linha por busca": excluir exige o número da linha, então a regra manda buscar a linha antes e confirmar com o usuário. Cabeçalhos verificados na planilha 1SvPX9rqbM103E5Qkw8x4BW4mlaD6od_dT9bU4cTjWTU: Marcas = marca | segmento | produto | tom_de_voz | restricoes; Briefings = id | briefing | latitude | longitude; Rascunhos = sessao | id | briefing.

Implementação (JSONs locais + n8n, só o W01): 4 nós Google Sheets Tool novos ligados como ai_tool ao Agente de Briefing — [W01] Buscar na planilha (Get Row(s), aba/coluna/valor por $fromAI), [W01] Incluir ou editar peça (Append or Update, Grade Contextual fixa, chave id, 19 colunas por $fromAI), [W01] Incluir ou editar marca (Append or Update, Marcas fixa, chave marca, 5 colunas por $fromAI), [W01] Excluir linha (Delete Rows or Columns, To Delete=Rows, Start Row Number por $fromAI, 1 linha) — mais o IF [W01] É resposta de planilha? entre o agente e Guardar versão (saída verdadeira sem conexão: respostas de planilha não entram no rascunho de briefing; saída falsa → Guardar versão). Prompt da IRIS ganhou a seção GESTÃO DE PLANILHAS (respostas começam com "PLANILHA:", sem JSON de briefing; edição só dos campos informados, com consulta prévia; exclusão só após confirmação com SIM). W01: 12 → 17 nós funcionais; Lean total: 30 → 35. Publicado versão 2c24fe24 em 2026-12-10 18:59. Diferença live-only: na ferramenta de peça, as 10 colunas da grade não listadas (clima, clima_fonte, temperatura_c, precipitacao_mm, probabilidade_chuva, codigo_wmo, leitura_s, duracao_s, aprovador, aprovado_em) ficaram Fixed e vazias no n8n.

Teste de gestão (chat de produção, 2026-12-10 19:00–19:06, versão 2c24fe24): TUDO PASSOU, nenhum erro. Marca TESTE GESTAO: incluída (linha 2, Marcas), editada (segmento → "teste editado", demais campos preservados), excluída após pedir confirmação e receber SIM. Peça TESTE-001: incluída (linha 26, Grade Contextual), editada (texto alterado; clima=INSTITUCIONAL e temperatura_c=22 preenchidos manualmente antes foram PRESERVADOS — as colunas Fixed vazias não apagaram os valores), excluída após confirmação com SIM. Nenhum dado real alterado; registros de teste removidos ao final (Marcas só com cabeçalho; grade linhas 2–25 intactas, B-117/B-121/B-126/B-139).

Regra de escopo (mesmo dia, após o Ivan mostrar que a IRIS ensinou receita de arroz no chat): prompt da IRIS ganhou a seção ESCOPO — ASSUNTOS FORA DO PROPÓSITO (só atende CONTEXT.AI: briefing DOOH, marcas, peças, grade e gestão de planilhas; qualquer outro pedido é recusado em uma frase com redirecionamento, sem ensinar/explicar o assunto). Publicado versão cebec709 em 2026-12-10 19:02. Teste no chat: "quero uma receita de arroz" → recusado ("Aqui no CONTEXT.AI eu só consigo ajudar com campanhas de publicidade contextual DOOH. Qual é a marca que vamos promover?"); "quero fazer uma campanha para a AUREON" → prosseguiu com o briefing normalmente. W02 e W03 não foram tocados em nenhuma das duas mudanças.
