# Resultado do Tema 3 · 1.0.0

O fechamento de 11/12/2026 considera os lotes T3-FINAL-A e T3-FINAL-B. A campanha VÉLORA foi usada para testar o fluxo operacional e não integra a amostra de avaliação criativa.

## Medição

1. **Cobertura.** Cada marca tem 12 textos distintos. Três ambientes, dois horários e dois cenários de chuva compõem a matriz.
2. **Formato.** O código reconta as palavras do corpo e compara o tempo de leitura registrado com a duração da tela. Título e chamada são campos separados. Shopping admite 10 palavras em 8 segundos, varejo 9 em 6 e metrô 7 em 5. As 24 peças passaram.
3. **Revisão.** A amostra contém cinco peças por marca. Conferimos identificador, marca, ambiente, título, texto e chamada com a versão final. Nove respostas foram “Aprovo sem reescrita”. B-V11 recebeu “Rejeito”. O formulário de origem prevalece sobre o resumo antigo de 40%. Grupo e data estão em branco, portanto a atribuição a outro grupo não foi comprovada.
4. **Controle de aprovação.** Cruzamos os 10 registros vigentes ou futuros e 11 históricos com a grade de origem. Todos tinham revisão APTA, decisão APROVADO, aprovador e data. O CSV registra apenas a presença dos dois últimos campos. A conferência é uma fotografia da base no fechamento.

## Teste integrado

No lote B-564, o envio agrupado reuniu quatro versões e retornou três envios pelo Gmail. As decisões registradas foram três aprovações e uma rejeição. O reagendamento encontrou seis novas janelas em 14 e 17/12 e gerou uma mensagem por aprovador. O chat consultou o resultado e a repetição do cálculo climático retornou sem alterações.

As 20 linhas em [testes](dados/testes.csv) consolidam verificações de etapas distintas. A última linha reflete a avaliação original. Os scripts locais validam os arquivos, sem refazer chamadas de IA, e-mails ou decisões humanas.

## Limites observados

- Os lotes B-564 e B-616 apresentaram quatro sobreposições de painel e horário. Conferir o inventário antes de qualquer utilização real. A revisão das reservas evita escolher uma janela ocupada, mas não arbitra todos os conflitos de campanhas já cadastradas.
- A seleção meteorológica e os exemplos de reagendamento usam São Paulo. O reagendamento procura datas futuras autorizadas para reservas ainda sem decisão. Um código de peça pode conservar a data original.
- Os links de decisão do protótipo usam parâmetros de URL. Antes de uso externo, exigir autenticação do aprovador e confirmação explícita em página protegida. Manter o acesso restrito a uma demonstração controlada.
