# IRIS · CONTEXT.AI

**Grupo 3 · Tema 3 · Criativo contextual DOOH**  
Versão final congelada **1.0.0** · 11 de dezembro de 2026

A IRIS recebe um briefing em português, cria textos para telas digitais e consulta a previsão do tempo em São Paulo. A equipe revisa as versões em um e-mail agrupado por campanha. Cada versão tem sua própria decisão, registrada no Google Sheets.

## Materiais da apresentação

- [Apresentação final (PowerPoint)](materiais/IRIS-Apresentacao-Final.pptx)
- [Demonstração técnica narrada no n8n (MP4, 2 min)](materiais/IRIS-Demonstracao-Tecnica-Narrada.mp4)
- [Animação do fluxo no n8n (MP4, 2 min, Full HD)](materiais/IRIS-n8n-Animada.mp4)
- [Documentação completa (Word)](materiais/IRIS-Documentacao-Completa.docx)

A animação acima foi compactada para facilitar o download. Para recuperar o arquivo original sem recompressão, consulte as [instruções de montagem](materiais/original/).

## Critério de sucesso medido

| Critério | Resultado no fechamento | Evidência |
|---|---|---|
| Duas campanhas, 12 variações por campanha | Brisa Paulista e Passo Urbano, 12 cada | [24 variações](dados/variacoes.csv) |
| 100% dentro do formato | 24/24 com texto e leitura dentro dos limites | [Conferência local](scripts/validar.py) |
| Pelo menos 9 em 10 sem reescrita | 9 aprovações e 1 rejeição, 90% | [Avaliação](dados/avaliacao.csv) |
| Aprovação humana antes de entrar na grade | 21/21 registros conferidos com decisão, identificação e data | [Recorte anonimizado](dados/conferencia.csv) |

O formulário original não identifica o grupo avaliador nem a data. A contagem das respostas foi verificada. A autoria externa permanece sem confirmação. Veja [método e limitações](RELATORIO-FINAL.md).

## Como a campanha percorre o sistema

| Fluxo importável | Responsabilidade |
|---|---|
| [W01 · Briefing](workflows/01-briefing-estrategico.json) | Consulta marca, mantém contexto, recebe APROVO e exibe o andamento na próxima interação. |
| [W02 · Criação](workflows/02-pipeline-criativo.json) | Consulta Open-Meteo, monta a matriz, redige, revisa e mede os textos. |
| [W03 · Grade](workflows/03-aprovacao-grade.json) | Agrupa versões por aprovador, revê o clima a cada hora e procura janelas para reservas. |
| [W03b · Decisão](workflows/03b-registrar-decisao.json) | Registra a primeira decisão válida por peça, atualiza a grade e avisa a IRIS. |
| [W00 · Erros](workflows/00-monitor-erros.json) | Recebe falhas dos fluxos configurados. |

A confirmação do briefing autoriza a criação. A entrada na grade depende da revisão de cada peça. A exibição física em painéis está fora do escopo do protótipo.

## Reprodução

Com Python 3 e Node.js, execute na raiz do repositório.

```sh
python scripts/validar.py
node scripts/validar-js.cjs
```

Essas verificações locais leem os arquivos congelados. A demonstração conectada exige [configuração do n8n e da planilha](workflows/BUILD-NOTES.md). Os fluxos são entregues desativados e sem credenciais.

[20 cenários](dados/testes.csv) · [Prompts](PROMPTS.md) · [Arquitetura](DESIGN-LEAN.md) · [Fluxograma inicial](Fluxograma-DOOH.pdf) · [Histórico do projeto](ANALISE.md)
