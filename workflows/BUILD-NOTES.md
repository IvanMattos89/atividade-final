# Instalação em ambiente isolado

Conserve os arquivos públicos intactos. Configure cópias locais em uma instância de teste. Não envie as cópias preenchidas ao GitHub.

1. Crie uma planilha Google com as nove abas de [planilha.json](../dados/planilha.json). Para cada aba, cole a lista A1 horizontalmente como cabeçalhos. Quando A2 contiver uma fórmula, cole apenas a fórmula na célula A2 e deixe a área de resultados livre. Use localidade Brasil, nomes de funções em inglês, recálculo por minuto e fuso America/Los_Angeles para reproduzir a origem. As duas fórmulas de veiculação convertem esse relógio para São Paulo. Se usar America/Sao_Paulo, substitua a expressão de horasp pelo valor de relogio sem somar horas. Os horários de início e fim são textos ISO com deslocamento -03:00.
2. Configure o n8n em America/Sao_Paulo. Importe W00, W03, W02, W01 e W03b. Mantenha todos desativados enquanto configura. Associe as credenciais de Google Sheets, Gemini e Gmail nos respectivos nós. Restrinja o chat aos usuários autorizados.
3. Substitua ID_PLANILHA pelo ID da planilha e ID_ABA_PAINEL pelo gid numérico da aba IRIS ao vivo. Confira os campos dos nós Sheets. Escolha W00 como fluxo de erro nas configurações dos outros quatro fluxos.
4. Resolva ID_W03 em W02 e W03b, ID_W02 em W01 e ID_W01 em W03b. Selecione o workflow local correspondente no editor de cada chamada. Mantenha os nomes dos nós usados nas expressões.
5. Em W03 e W03b, substitua os três endereços aprovador1 a aprovador3 no domínio example.invalid pelos mesmos três endereços de teste autorizados. Ajuste n8n.example.invalid para o host HTTPS da sua instância e confira a URL de produção do webhook w03b-decisao. Não publique os endereços reais.
6. Confira o corte numérico 564 nos nós de seleção e reconciliação de W03 e na identificação da próxima fila de W03b. Ele exclui lotes antigos da instância de origem. Em uma instalação vazia, ajuste-o para o primeiro briefing autorizado antes de habilitar envios. Preserve os bloqueios de teste.
7. Teste primeiro a leitura do clima e a criação em uma planilha isolada. Para o teste completo, restrinja os destinatários, confira as permissões de escrita e exclusão, publique as dependências e só então habilite o agendamento. A aprovação por link grava uma decisão real nessa base.

## Demonstração sugerida

Use uma campanha fictícia em São Paulo com duas datas futuras dentro do horizonte de 16 dias. Informe shopping, varejo e metrô, às 9h e 17h, com e sem chuva. Após conferir o briefing, envie APROVO no ambiente de teste. Compare uma peça com o limite da tela, confira o e-mail e registre uma decisão. Consulte o identificador no chat e confira a aba Veiculação aprovada. A aba Histórico de veiculação separa as janelas encerradas.
