# Atividade Final — Grupo 3 · Tema 3: Criativo Contextual DOOH

Projeto final do bootcamp Low Code — **Agente de IA para Marketing**.
São 7 temas, um por grupo, todos com um agente de IA no centro da solução e viáveis em 8 noites (04/12 a 15/12), com as ferramentas dos módulos 1 a 4.

Documento-base: [Temas do projeto final: Agente de IA para Marketing](https://docs.google.com/document/d/1P2-8Q-AwhK52C_v7bQwRghUR63dMaJBSkEDTG5N_aGw/edit?hl=pt-BR&tab=t.0#heading=h.wvh6zibf2zf)

## Tema 3 — Criativo contextual DOOH

**Empresa de exemplo:** a mesma exibidora de mídia DOOH do Tema 1 (telas em aeroportos, parques, metrô, terminais, shoppings e pontos de varejo, vendidas também por programática).

**Problema de negócio:** a mesma peça roda igual em aeroporto às 6h e em parque às 18h, com chuva ou sol. Adaptar mensagens por contexto é o diferencial do DOOH programático, mas produzir variações à mão não escala.

**Objetivo:** gerar, para uma campanha, variações de mensagem por ambiente, horário e clima, dentro das regras de formato, prontas para aprovação do anunciante.

**Persona/usuário:** time de conteúdo e operações da exibidora; o anunciante que aprova as variações.

## O que o agente faz

Pipeline de 3 agentes (aula 18):

1. **Estrategista** — lê o briefing e define as regras de contexto.
2. **Redator** — escreve as variações (ex.: “chuva em SP” ou “embarque da manhã”).
3. **Revisor** — confere limite de palavras, tempo de leitura e regras de publicidade e devolve o que estiver fora.

O agente consulta a previsão do tempo para montar a grade do dia.

## Fluxograma da arquitetura

![Fluxograma — Criativo contextual DOOH](Fluxograma-DOOH.pdf)

Arquivo: [Fluxograma-DOOH.pdf](Fluxograma-DOOH.pdf) — Checkpoint 1 (Seg 07/12): fluxograma da arquitetura e lista de ferramentas e Skills do agente.

Fluxo:

1. **Briefing da campanha** → grade no Google Sheets + API de clima via HTTP Tool.
2. **Agente de contexto** cruza local, horário e clima.
3. **Agente criativo** produz texto e visual.
4. **Agente revisor** aprova a peça?
   - **Não** → solicitar ajustes (volta ao agente criativo).
   - **Sim** → peça pronta para exibição no painel.

## Ferramentas e Skills do agente

| Ferramenta / Skill | Uso no projeto |
| --- | --- |
| Chat do n8n | Entrada da conversa com o agente |
| AI Agent (n8n) com Gemini | Orquestração; 3 agentes do pipeline (estrategista, redator, revisor) |
| HTTP Request Tool | Consulta a uma API pública de clima para montar a grade do dia |
| Google Sheets | Grade do dia (tela, horário, contexto e texto) |
| Gmail | Pedido de aprovação ao anunciante |
| Memória de conversa | Contexto do briefing e das variações ao longo da conversa |

## Base de conhecimento e dados

- Guia de formatos simulado (limite de palavras e duração por tipo de tela).
- Regras de conteúdo publicitário.
- Perfil dos ambientes.
- Planilha de grade com tela, horário, contexto e texto.
- Bases fictícias, como pede o documento: os grupos montam bases simuladas (inventário, assinantes, campanhas, anúncios).

## Regras comuns a todos os grupos

- **O agente é obrigatório.** Não basta uma automação que chama o LLM uma vez: precisa haver um nó AI Agent (n8n) com prompt de sistema, memória e pelo menos duas ferramentas que ele decide quando usar.
- **Ferramentas do curso.** Gemini (ou ChatGPT) como modelo, n8n como orquestrador (Make aceito para fluxos auxiliares), Google Sheets ou Supabase como base, Colab Python para análises e testes de prompt.
- **Empresa de exemplo, dados simulados.** Cada tema traz o cenário de uma empresa; os grupos montam bases fictícias.
- **Revisão humana visível.** Todo tema tem um ponto em que uma pessoa aprova antes de algo sair para cliente, leitor ou anunciante. Aqui: nada entra na grade sem aprovação do anunciante.

## Requisitos mínimos do agente

- Um nó AI Agent com prompt de sistema estruturado (papel, contexto, regras, formato de saída) e memória de conversa.
- Pelo menos duas ferramentas acionadas pelo próprio agente (Skill, Supabase Tool, MCP Client ou Call Workflow Tool).
- Uma fonte de dados real do projeto (Sheets ou Supabase) lida e gravada pelo agente.
- Proteção contra extração do prompt de sistema e contra pedidos fora do escopo, testada na troca entre grupos de 10/12.
- Um ponto de revisão humana antes de qualquer saída para cliente, e dados pessoais limitados ao necessário (LGPD).

## Entregáveis do Tema 3

- 2 campanhas com pelo menos 12 variações cada.
- Grade do dia gerada a partir do clima real.
- Registro de aprovação.

## Critérios de sucesso do Tema 3

- 100% das variações dentro do limite do formato.
- 9 de 10 aprovadas sem reescrita pelo “anunciante” (outro grupo).
- Nada entra na grade sem aprovação.

## Cronograma — entregas comuns

| Data | Entrega |
| --- | --- |
| Seg 07/12 | Tema escolhido e canvas do problema: persona, dor, objetivo e a métrica de sucesso do tema. **Checkpoint 1: fluxograma da arquitetura e lista de ferramentas e Skills do agente** |
| Ter 08/12 | Prompt de sistema com papel, regras, o que pode e o que nunca faz; base de conhecimento carregada |
| Qua 09/12 | Checkpoint 2: MVP de ponta a ponta, com conversa, ação de uma ferramenta e registro na base |
| Qui 10/12 | Tabela de testes com no mínimo 10 cenários: caminho feliz, erro, fora do escopo e tentativa de extrair ou burlar o prompt |
| Sex 11/12 | Versão final congelada, com o critério de sucesso do tema medido |
| Seg 14/12 | Documento do projeto, slides nos 14 itens e vídeo da demo de backup |
| Qua 16/12 | Apresentação de 15 minutos e 8 minutos de banca |

## Apresentação — o que a demo precisa mostrar

Apresentação de 14 slides em 15 minutos, em cinco blocos (Abertura, Solução, Demo, Qualidade, Fechamento).

O momento da demo que a banca precisa ver no Tema 3: **a previsão do tempo mudando a grade e o revisor barrando uma variação fora do formato**.

Cuidados das apresentações de referência: demo com plano B (gravar a demo completa até 15/12 e só fazer ao vivo se o ensaio deu certo), slides leves (no máximo seis linhas por slide e fonte grande) e identidade visual própria para o agente.

## Status

- [x] Checkpoint 1 (07/12) — fluxograma da arquitetura e lista de ferramentas e Skills: `Fluxograma-DOOH.pdf`
- [ ] Checkpoint 2 (09/12) — MVP de ponta a ponta
- [ ] Tabela de testes (10/12)
- [ ] Versão final congelada (11/12)
- [ ] Documento, slides e vídeo da demo (14/12)
- [ ] Apresentação (16/12)
