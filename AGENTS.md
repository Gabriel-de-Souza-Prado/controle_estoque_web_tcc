# Orientações para continuar este projeto

Antes de analisar requisitos ou alterar o código, leia `docs/conferencia-aulas.md`.
Esse arquivo registra as aulas fornecidas pelo usuário, os requisitos confirmados,
as decisões do usuário e as pendências da revisão. Atualize-o conforme novas aulas
forem analisadas ou uma pendência mudar de situação.

- O projeto é o controle de equipamentos de TI de Programação para Web III.
  Não o associe a outros projetos de TCC apesar dos nomes antigos da pasta e do pacote.
- Mantenha o escopo em uma entidade principal, Equipamento, com um CRUD completo.
- Preserve o acesso por dono na API: a identidade vem do token e cada usuário
  consulta, edita e exclui apenas os próprios equipamentos.
- Confira alterações contra as aulas já analisadas. Distinga exigências explícitas
  do professor, decisões do usuário e sugestões técnicas; não atribua ao professor
  regras de aulas que ainda não foram fornecidas.
- Nos Encontros 04–05, o fluxo confirmado é controller → service → repository → banco.
  Mantenha consultas e gravações nos repositories; services não devem usar HTTPException
  nem executar SQL. O main registra os tradutores de exceções para HTTP, como pede a aula.
  As regras existentes estão descritas em `docs/regras-de-negocio.md`.
- Conforme o Encontro 07, compare o dono no service ao buscar um equipamento por id;
  edição e exclusão devem passar por essa verificação. O repository filtra as listas
  por dono. Erros de validação são traduzidos em `app/validacao.py` na camada HTTP.
- Os exemplos de Livro, Produto e Treino são referências didáticas. Adapte os
  conceitos a Equipamento sem importar módulos ou campos desnecessários.
- Prefira mudanças pequenas que o aluno consiga explicar na apresentação.
- Conforme o Encontro 09, preserve rotas nomeadas e a sessão no Provider acima
  do MaterialApp. Use read para ações e watch para telas que acompanham a sessão;
  não passe a sessão pelos construtores. Logout apaga a sessão e limpa a pilha.
  A persistência já implementada antecipa conteúdo seguinte; não a remova para
  reproduzir o estágio intermediário em que F5 apagava a sessão.
- O Encontro 10 confirmou cadastro seguido do login existente, TokenRepository,
  restauração antes do runApp e Provider.value para a sessão já criada. Na restauração,
  remova o token em 401; falha de rede ou 500 não comprova que ele é inválido.
  Após autorização do usuário, o AuthService valida nome/e-mail/senha antes da rede.
  Operações de equipamentos com 401 encerram a sessão correspondente e o guarda
  mostra login; erros 500 ou de rede mantêm a sessão. Uma resposta atrasada de um
  token anterior não deve apagar uma sessão nova. Services continuam sem widgets/HTTP.
- O Encontro 11 confirmou Future guardado no initState, estados waiting → erro →
  vazio → lista e detalhe buscando de novo pelo id. Preserve a volta sem recarregar
  a lista quando não houve mudança. Nas novas tentativas, registre pedido.ignore()
  para tratar respostas de erro que cheguem antes do rebuild; o FutureBuilder
  continua exibindo o erro. Há regressão de 404 repetido e de carregamento nos testes.
- O destino das alterações é o sistema online no Render com PostgreSQL no Neon.
  O usuário confirmou o workspace WEB III - ESTOQUE. Trabalhe somente nos serviços
  progweb3-estoque-app e progweb3-estoque-api. Não acesse nem altere gestati-demo
  ou os recursos do My Workspace; pertencem ao TCC pronto e estão fora do escopo.
  Preserve API_URL no build web e ENDERECO_DO_APP no CORS. Testes locais, mocks e
  SQL gerado offline não comprovam o fluxo publicado; registre e conclua a validação
  online antes de afirmar que a versão no ar recebeu e executa as alterações.
- A cópia local não contém `.git`. Não trate uma alteração local como publicada,
  commitada ou entregue sem verificar a ação correspondente.
