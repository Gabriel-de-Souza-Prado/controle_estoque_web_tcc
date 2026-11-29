# Conferência das aulas de Programação para Web III

Registro cumulativo da revisão iniciada em 29/11/2026. O sistema gerencia
equipamentos de TI com FastAPI, Flutter e banco relacional. O objetivo é cumprir
as aulas e conseguir explicar o código em uma apresentação de até 15 minutos.
Os requisitos abaixo vêm dos materiais fornecidos pelo usuário nesta conversa;
as decisões do usuário e as observações técnicas estão identificadas à parte.

## Decisões do usuário

- Manter uma entidade principal, Equipamento, e um CRUD completo, com escopo simples.
- Este projeto não tem relação com os outros projetos de TCC do usuário.
- Ficha do projeto, validação da ficha com o professor e protótipo não entram
  nas pendências desta revisão. Isso é uma decisão de escopo da revisão,
  não uma dispensa concedida pelo professor.
- Todos os encontros foram enviados na plataforma, conforme informado pelo usuário.
- Não preparar o ambiente local nesta etapa; a aplicação já está publicada.
  A configuração local permanece documentada para quando for necessária.
- PostgreSQL no Neon é o contexto da publicação informado pelo usuário; não há
  pedido para voltar ao SQLite nem para alterar o banco nesta revisão.
- Corrigir agora o acesso por dono, com base no Encontro 01.
- Após a revisão do Encontro 07, o usuário autorizou corrigir a migração de departamento,
  completar as mensagens de validação em português e colocar a comparação de dono no service.
- O usuário reforçou no Encontro 08 que todas as alterações precisam funcionar no
  sistema online. A aceitação final deve incluir publicação e verificação do fluxo
  no app/API publicados com PostgreSQL no Neon; testes locais não substituem essa prova.
- Após a análise do Encontro 08, o usuário autorizou ajustar o layout pendente do login.
- Após a análise do Encontro 09, o usuário pediu resolver as pendências antes
  de continuar: centralizar os retornos à listagem na composição das rotas e
  avançar na publicação/validação das correções já autorizadas.
- Após a análise do Encontro 10, o usuário autorizou corrigir os pontos encontrados:
  validação do cadastro antes da rede, retorno ao login por 401 durante operações
  e mensagens de conexão apropriadas ao sistema publicado.

## Roteiro da apresentação

Fonte: imagem do roteiro enviada pelo usuário.

- 1 minuto: o que o sistema faz e para quem.
- 7 minutos: entrar, criar, editar, buscar, mostrar uma recusa, excluir e sair.
- 4 minutos: seguir uma rota por controller, service e repository, mostrar uma
  tela, demonstrar a identidade pelo token e executar um teste de endpoint e um de widget.
- 3 minutos: responder sobre qualquer linha indicada pelo professor.
- Preparar README suficiente para execução do zero, sistema online, testes,
  usuário e registros de demonstração, recusa ensaiada e ensaio com cronômetro.

## Encontro 01

Fonte: "Kick-off: o livro, a arquitetura e o primeiro protótipo".

Requisitos explícitos:

- Tema próprio e escopo pequeno, com uma entidade principal.
- Cadastro e login, senha em hash e JWT para as requisições seguintes.
- CRUD pela API e pelo app: criar, listar, detalhar, atualizar e apagar.
- Relacionamento um-para-muitos: cada registro pertence a um usuário;
  vínculo automático na criação; cada pessoa só enxerga os próprios dados.
- Validação no app antes de enviar, inclusive e-mail malformado, e validação na API.
- Busca ou filtro na listagem e feedback visual das ações.
- Histórico Git evolutivo; o aluno deve conseguir explicar qualquer linha do código.
- As cinco telas são login, cadastro, listagem, formulário criar/editar e detalhe
  com confirmação de exclusão. A evidência do protótipo foi retirada do escopo da revisão pelo usuário.

Situação e ações:

- O código tinha estoque compartilhado e uma anotação local de autorização do professor.
  Essa anotação não foi aceita como fundamento após a leitura da aula e a decisão do usuário.
- Controller, service e repository foram ajustados para usar o usuário do token
  na listagem, nos filtros e na consulta por id. Edição e exclusão passam pela consulta protegida.
- Id inexistente ou pertencente a outra conta retorna 404 com a mesma mensagem.
- Criar ou editar com `dono_id` no JSON não permite escolher ou transferir a propriedade.
- Registros antigos sem dono ficam ocultos; não houve atribuição de donos nem mudança no banco online.
- DTI continua único no sistema inteiro, conforme a regra já existente.
- Testes e documentação atualizados. Suíte do backend: 39 testes e 36 subtestes passando,
  com Python 3.14.8 e pytest 9.2.0 e dependências já instaladas na máquina.
- A correção está na cópia local e ainda não foi publicada nesta revisão.

Pendência funcional antecipada: cadastro no Flutter ainda não barra e-mail
malformado antes de enviar; a API valida com EmailStr. Conferir nas aulas de cadastro e validação.
A tela de movimentações é provisória; o material analisado não exige um módulo separado para ela.

## Encontro 02

Fonte: "O ambiente e a API respondendo".

Requisitos explícitos:

- Ambiente Python, Git e editor; dependências com `poetry.lock` ou `requirements.txt`.
- FastAPI, Uvicorn, endpoint raiz, listagem da entidade e documentação `/docs`.
- Compreender cliente-servidor, JSON, verbo/caminho/cabeçalhos/corpo e códigos HTTP.
- `.gitignore` deve excluir `.venv/` e `__pycache__/`.
- A partir deste encontro, uma branch por encontro e entrada na main por Pull Request,
  com descrição e merge. O envio na plataforma já foi confirmado pelo usuário.

Situação:

- `pyproject.toml`, `poetry.lock`, instância FastAPI, raiz, listagem e exclusões presentes.
- Verificação via TestClient e SQLite temporário: raiz local 200, `/docs` 200,
  OpenAPI com raiz e listagem, lista sem token 401, lista autenticada 200 com JSON.
- Com `ENDERECO_DO_APP`, a raiz retorna 307 para o app; é uma evolução para publicação.
- API na raiz do repositório em `app/`, Flutter em `frontend/`; organização documentada,
  diferente dos nomes de pasta do exemplo. Não reorganizar apenas para imitar o exemplo.
- Python 3.14 é a versão declarada no projeto; 3.12 aparece como exemplo na aula.
- Nesta máquina, Python funciona pelo caminho completo. O comando `python` aponta
  para WindowsApps e Poetry não foi encontrado no PATH. Usuário decidiu não alterar agora.
- Não há `.git` nesta cópia: branches, PRs e merges não foram auditados.

## Encontro 03

Fonte: "Models e Controllers: o projeto ganha forma".

Requisitos explícitos:

- Organizar `app/<entidade>/` com `__init__.py`, `schemas.py` e `controller.py`.
- `schemas.py` contém contratos Pydantic; `models.py` fica reservado às tabelas do banco.
- Separar Criar, Público e Atualizar. Entrada sem id; id de edição vem do caminho.
- Usar BaseModel e Field para validação; dados incompatíveis retornam 422.
- Criar APIRouter com prefix e tags por entidade; registrar com include_router no main.
- Declarar response_model nas rotas do CRUD que devolvem dados; senha e hash não saem
  nos contratos públicos de usuário.
- Criar com POST/201, listar e detalhar com GET/200, atualizar com PATCH/200,
  apagar com DELETE/204 sem corpo; id inexistente retorna 404.
- PATCH recebe campos opcionais e usa `model_dump(exclude_unset=True)` para
  preservar os campos omitidos. Omissão não equivale a enviar null.
- O main deve se concentrar em compor a aplicação e registrar roteadores.
- Lista em memória é a etapa didática desse encontro; banco e repository chegam no Encontro 04.

Situação:

- Contratos, organização por assunto, routers, validações, CRUD e códigos estão implementados.
- A pasta `produtos/` contém a entidade Equipamento, com rotas `/equipamentos`;
  o nome da pasta é legado. Uma renomeação não é necessária para cumprir a separação.
- O projeto já usa SQLAlchemy e service/repository; não voltar à lista em memória.
- O PATCH usa exclude_unset no service. Campos obrigatórios enviados explicitamente
  como null são recusados; observação pode ser limpa fora de manutenção.
- O main registra os routers e também configura CORS, tratamento HTTP dos erros,
  rota raiz e execução direta do Uvicorn. Não contém CRUD, regras de estoque nem SQL,
  mas vai além do exemplo de main mínimo. Os Encontros 04–05 confirmaram explicitamente
  que o tradutor de exceções deve ser registrado no main; essa parte não é uma pendência.
  CORS e a rota de redirecionamento continuam como infraestrutura da publicação.
- A rota técnica `/` não declara response_model; todas as rotas de equipamentos
  e usuários que retornam dados possuem contrato de saída. DELETE não tem response_model.
- Nesta etapa foram alterados apenas este registro e as orientações AGENTS.md;
  nenhum código de execução foi alterado e a suíte não foi repetida.

## Encontros 04 e 05

Fontes: "Antes de implementar: o problema, o mapa e o fluxo";
"Banco, Repository e Service: as três camadas";
"Tutorial: da pasta vazia às três camadas".

Requisitos explícitos:

- Fluxo final: controller → service → repository → banco. O acesso direto do
  controller ao repository aparece apenas na etapa intermediária do Encontro 04.
- Controller recebe, delega e responde, sem SQL, if de regra ou try/except repetido.
- Service decide as regras e levanta exceções próprias; não usa HTTPException,
  status_code, db.query ou imports de SQLAlchemy.
- Repository concentra consultas e gravações. Seus métodos devolvem dados ou None;
  não escolhem números HTTP nem decidem recusas de negócio.
- database.py é infraestrutura comum: DATABASE_URL, engine, SessionLocal, Base e get_db.
  A URL vem do ambiente, sem padrão silencioso. A sessão é entregue por yield e
  fechada em finally, inclusive em caso de erro.
- Models SQLAlchemy descrevem as tabelas; schemas Pydantic descrevem contratos.
  O schema público usa ConfigDict(from_attributes=True) para ler os objetos do ORM.
- O exemplo converte os schemas com model_dump no controller; o service recebe dict.
  PATCH usa exclude_unset=True antes de repassar as mudanças.
- O tutorial agrupa as recusas numa exceção de base e registra seu tradutor
  uma vez no main, usando @app.exception_handler. As rotas não precisam de try/except.
- Escrever as regras próprias em docs/regras-de-negocio.md, com RN01, RN02 etc.,
  em linguagem compreensível ao usuário; relacioná-las às decisões implementadas.
- Comprovar persistência após reiniciar a API e conferir os registros por um cliente de banco.
- Proteger .env e arquivos locais no .gitignore; SQLAlchemy, python-dotenv e driver
  psycopg constam das dependências. PostgreSQL é o alvo final; SQLite é apoio inicial.
- A troca de banco não deve exigir alterações nas regras ou nos controllers.
- As regras da biblioteca são exemplos; o trabalho pede a entidade e as regras do aluno.

Conferência do projeto:

- Os dois módulos têm controller, schemas, models, service, repository e erros.
- Conferência estática: consultas e operações de gravação em app/ estão somente
  nos repositories; os services não importam FastAPI/SQLAlchemy nem usam HTTPException
  ou status_code; os controllers não possuem if de regra ou try/except.
- database.py centraliza a configuração, usa os.environ["DATABASE_URL"] e fecha
  a sessão em finally. A opção específica do SQLite também fica nesse arquivo.
- Models, from_attributes e add/commit/refresh estão presentes. A criação e evolução
  das tabelas já usam Alembic, evolução prevista pelo próprio material para o encontro seguinte.
- Os handlers no main.py seguem a localização explicitamente pedida pelo professor.
- Diferença de implementação: o projeto usa classes e injeta repositories nos services
  por dependencias.py. A sessão não atravessa o service, enquanto o exemplo usa funções
  que recebem db e apenas o repassam. Essa diferença preserva as responsabilidades.
- Diferença a acompanhar: EquipamentoService importa schemas e faz model_dump;
  UsuarioService constrói o schema Token. No exemplo, a conversão do contrato fica
  no controller. Não existe SQL ou HTTPException nesses services, mas a dependência
  dos contratos Pydantic é um acoplamento adicional em relação ao desenho da aula.
- Os controllers também importam o model Usuario para anotar a dependência de
  autenticação. Não fazem consultas com ele. O Encontro 06 confirmou esse uso:
  o exemplo de GET /usuarios/eu também recebe Usuario por Depends.
- Diferença no tratamento de erros: produtos/erros.py tem exceções próprias independentes
  e um handler para cada uma no main, em vez de uma exceção de base e um handler agrupado.
  A tradução permanece centralizada, com 404/409/400 para as recusas correspondentes;
  agrupar é uma possível aproximação ao exemplo, sem mudar as regras.
- Faltava docs/regras-de-negocio.md. Foi criado documentando somente regras existentes:
  RN01 DTI único no sistema inteiro, RN02 situações permitidas, RN03 observação
  obrigatória em manutenção e RN04 acesso exclusivo pelo dono. O README aponta para ele.
- Não foram criadas regras de empréstimo, restrições de exclusão por situação nem módulos novos.
- A persistência no Neon e a consulta por SELECT não foram verificadas ao vivo nesta etapa.
  O usuário informa que a publicação já usa PostgreSQL no Neon.
- Alterados apenas os arquivos de documentação e orientação; nenhum código de execução
  foi alterado e os testes não foram repetidos. A última suíte completa do backend teve 39 testes passando.

## Encontro 06

Fontes: "Antes de implementar: cadastro, login e a porta trancada" e
"Tutorial: cadastro, login e a porta trancada".

Requisitos explícitos:

- Módulo usuarios com model, schemas, erros, repository, service e controller.
- Usuario guarda id, nome, email único e senha_hash; não há coluna senha.
- Cadastro aberto por POST /usuarios/: nome com pelo menos dois caracteres,
  e-mail validado por EmailStr e senha com pelo menos seis caracteres.
- UsuarioPublico expõe id, nome e email, sem senha e sem hash. Cadastro retorna 201;
  e-mail repetido retorna 409 e dados inválidos retornam 422.
- Hash bcrypt com sal gerado pela biblioteca; senha correta confere com checkpw.
  A senha em texto não é repassada ao repository para gravação.
- seguranca.py fica em app/ e concentra hash e JWT usados por todo o sistema.
- SECRET_KEY vem do ambiente, sem padrão público, com pelo menos 32 caracteres
  na configuração indicada pela aula; .env fica fora do Git.
- JWT assinado com HS256, contendo sub como id do usuário em texto e exp,
  com validade de 60 minutos, sem senha ou informação sensível no conteúdo.
- POST /usuarios/login recebe formulário OAuth2PasswordRequestForm:
  username transporta o e-mail e password transporta a senha; não recebe JSON.
- Login correto retorna 200 e Token com access_token e token_type bearer.
  Credenciais inválidas retornam 401 com mensagem que não distingue e-mail e senha.
- OAuth2PasswordBearer aponta tokenUrl para /usuarios/login. As chamadas protegidas
  enviam Authorization: Bearer e o Swagger deve anunciar o esquema no Authorize.
- get_current_user confere o token e consulta a existência da conta; conta inexistente
  ou token inválido/vencido retorna 401. O tradutor inclui WWW-Authenticate: Bearer.
- GET /usuarios/eu devolve o usuário autenticado. O exemplo recebe o model Usuario
  por Depends no controller, confirmando que esse uso não é acesso a dados na rota.
- Todas as operações da entidade principal exigem autenticação. O exemplo protege
  o router inteiro; quando precisa da identidade, a rota pode pedir a dependência como parâmetro.
- Cadastro e login continuam públicos nesta etapa. Papéis de administrador não
  são exigidos neste encontro. Autenticação e autorização são conceitos distintos.
- Nestes materiais do Encontro 06, Alembic e o vínculo do dono ficaram para a próxima aula.
  A indicação anterior de que Alembic entraria já no encontro seguinte ao 05 não
  deve ser interpretada como requisito faltante deste encontro.

Conferência do projeto:

- Cadastro, schemas, model sem senha, e-mail único, bcrypt, JWT e erros HTTP estão implementados.
- Os cinco endpoints de equipamentos pedem get_current_user individualmente,
  porque também usam o id para isolar os registros. Todas as operações estão protegidas,
  mesmo sem dependencies no APIRouter.
- get_current_user fica em dependencias.py: chama obter_usuario_id de seguranca.py
  e consulta UsuarioService.buscar. O exemplo concentra tudo em seguranca.py;
  a separação atual mantém a composição fora do código de hash e verificação do JWT.
- A verificação do JWT exige sub e exp e recusa ids não positivos ou inválidos,
  além de verificar assinatura, algoritmo e expiração.
- Diferença de fronteira confirmada: no exemplo, service.autenticar retorna Usuario;
  o controller chama criar_token e constrói Token. No projeto, UsuarioService.entrar
  chama a função de segurança e constrói Token; a rota apenas devolve. Funciona,
  mas mantém o service dependente do contrato Pydantic, como já registrado na revisão 04–05.
- Erros de usuário possuem classe de base, mas os handlers atuais são registrados
  individualmente no main. A tradução é centralizada e retorna os códigos pedidos.
- Alembic e dono já estão implementados. Não remover essas evoluções para imitar
  o estado intermediário em que a aula deixa todos os autenticados acessarem os dados.
- RN05 foi acrescentada a docs/regras-de-negocio.md documentando a unicidade de e-mail
  já existente. RN04 continua identificando a propriedade dos equipamentos no nosso projeto.

Verificação pontual executada com TestClient e SQLite em memória, sem usar o banco online:

- Cadastro 201 com somente id/nome/email; cadastro repetido 409.
- Nome curto, e-mail malformado e senha curta recusados com 422.
- Banco temporário contém apenas senha_hash; mesma senha para duas contas gera
  hashes bcrypt diferentes, ambos aceitos pela conferência.
- Login por formulário retorna 200 com bearer. Senha errada e conta inexistente
  retornam o mesmo corpo 401 com WWW-Authenticate: Bearer.
- JWT contém somente sub e exp; assinatura HS256 válida, id correto e expiração em 60 minutos.
- /usuarios/eu retorna 200 com a identidade correta e 401 sem token.
- Todo o CRUD de equipamentos retorna 401 sem token; listagem retorna 200 com token.
- Token vencido, assinatura errada, token malformado, sub/exp ausentes e id de conta
  inexistente retornam 401 com WWW-Authenticate: Bearer.
- OpenAPI aponta o password flow para /usuarios/login e declara segurança nas cinco operações de equipamentos.
- Não houve alteração em código de execução nem repetição da suíte completa;
  a verificação pontual passou. O uso visual do Swagger e a configuração da chave
  no serviço publicado não foram auditados nesta etapa.

## Encontro 07

Fonte: "O dono, o histórico do banco e a busca", apresentação e tutorial de quinze passos.

Requisitos explícitos:

- Relação um-para-muitos entre usuário e entidade principal: dono_id como ForeignKey
  nomeada, relationship nos dois models e back_populates ligando as duas pontas.
- dono_id aceita null para preservar registros anteriores à inclusão do dono;
  o schema público o apresenta, e os contratos de entrada não permitem escolhê-lo.
- O dono vem do token na criação. Listagem e filtros sempre restringem pelo dono;
  consultar, editar ou excluir registro alheio retorna 404, sem revelar sua existência.
- No desenho do exemplo, controller obtém Usuario por Depends; service atribui o dono,
  compara a propriedade no detalhe e decide a recusa; repository filtra a listagem por dono.
- O título da biblioteca passa a ser único dentro do acervo do usuário. Essa regra
  do exemplo não determina automaticamente o alcance da unicidade do DTI no estoque.
- Alembic substitui create_all no main. alembic.ini e alembic/ ficam na raiz do backend;
  env.py lê DATABASE_URL, importa os models, aponta Base.metadata e habilita modo batch.
- Migrações possuem revision/down_revision, upgrade e downgrade; upgrade head cria
  um banco novo e aplica mudanças em bancos existentes sem apagar os registros.
- Distinguir revision --autogenerate (escreve o arquivo) de upgrade head (aplica);
  current informa a versão do banco e heads/history mostram o histórico disponível.
- Busca parcial sem distinguir maiúsculas, filtro combinado e lista ordenada,
  executados na consulta ao banco. O exemplo usa titulo/disponivel; adaptar à entidade.
- field_validator com mensagens claras em português no POST e PATCH.
- README com configuração, .env, migrações, execução, arquitetura e demonstração pelo /docs.
- Checkpoint com PostgreSQL criado pelas migrações, duas contas, isolamento, busca/filtro,
  422 legível, versão do banco e conferência no cliente de banco.
- Leitores e empréstimos ilustram uma associação com dados próprios. O tutorial
  obrigatório implementa o dono (1:N); não exige adicionar um módulo de empréstimos ao estoque.

Conferência do projeto:

- ForeignKey fk_equipamentos_dono, dono/Usuario.equipamentos, back_populates e
  dono_id público e opcional para legado estão presentes.
- O dono vem do token; os testes existentes também cobrem tentativas de escolhê-lo
  ou transferi-lo pelo JSON. Listagem e filtros restringem por dono; GET/PATCH/DELETE
  alheios retornam 404. Isso confirma funcionalmente a correção feita após o Encontro 01.
- Diferença de camada: buscar no repository já filtra por id e dono. O service recebe
  None e levanta EquipamentoNaoEncontrado, em vez de comparar equipamento.dono_id com
  usuario_id como no exemplo. O comportamento é protegido, mas a comparação explícita
  no service é uma possível aproximação ao desenho ensinado; não foi alterada nesta etapa.
- A unicidade do DTI permanece global, inclusive entre contas; o exemplo permite
  títulos iguais em acervos diferentes. É uma diferença de domínio documentada,
  não uma autorização do professor para alguma adaptação específica. Não alterar o
  alcance da chave única sem considerar a regra do estoque e a migração correspondente.
- Busca por DTI e departamento usa ilike; status usa correspondência exata. Os filtros
  são combináveis e a lista ordena por modelo/DTI, sempre restrita à conta.
- O main não usa create_all. env.py, modelos importados, metadata, batch e histórico
  estão configurados. Há três revisões em sequência: 98fd8e4a56b9 (tabelas),
  071deb88fd35 (dono) e f7b92e2feb71 (departamento).
- README e Dockerfile usam alembic upgrade head. O head atual do nosso projeto
  é a terceira migração, não a segunda do exemplo da aula.
- As validações personalizadas de tamanho mínimo, campos nulos e limpeza de texto
  são compartilhadas pelo cadastro e PATCH e possuem frases em português.
  Mensagens padrão de campos ausentes, tipos e limites máximos ainda não foram traduzidas.

Verificações executadas somente em bancos temporários locais:

- Alembic 1.20.0 e Mako 1.4.1, conforme poetry.lock, foram instalados em .test-deps,
  já excluída do Git e da imagem Docker. A execução usou Python 3.14.8 e as bibliotecas
  existentes na máquina, incluindo SQLAlchemy 2.1.1 e FastAPI 0.142.2, diferentes
  das versões fixadas no projeto; não é uma validação do ambiente Poetry reproduzido.
- Em SQLite vazio, upgrade head aplicou as três migrações. As tabelas usuarios,
  equipamentos e alembic_version existem; dono_id, departamento e a FK nomeada
  foram conferidos; alembic_version ficou em f7b92e2feb71.
- A API foi executada com TestClient sobre o banco criado por Alembic, sem create_all.
  Criação com dono do token, isolamento de duas contas, busca com letras de caixa
  diferente, combinação DTI/departamento/status e 404 em acesso alheio passaram.
- DTI curto retornou 422 em português no POST e PATCH. DTI com 51 caracteres retornou
  422 com "String should have at most 50 characters": tradução apenas parcial.
- Em outro banco temporário, foi aplicada a revisão inicial, inserido um equipamento
  e aplicada a migração do dono. O registro foi preservado com dono_id nulo.
- Falha real reproduzida ao aplicar a migração de departamento nesse banco populado:
  OperationalError: "Cannot add a NOT NULL column with default value NULL".
  O arquivo f7b92e2feb71_adiciona_coluna_departamento.py acrescenta uma coluna
  obrigatória sem valor inicial para as linhas existentes. A subida do zero funciona,
  mas esse caminho de atualização com registros não funciona.
- O Neon não foi acessado, reiniciado ou migrado. Não houve alteração de código
  de execução nem repetição da suíte completa; a última suíte teve 39 testes passando,
  mas criava tabelas diretamente e não cobria esse defeito das migrações.

Pendências identificadas neste encontro:

- Corrigir o caminho de inclusão de departamento quando há registros anteriores,
  considerando que o arquivo já faz parte do histórico publicado. Definir o tratamento
  dos dados antigos e validar a atualização sem apagar registros; não rodar comandos
  de reset ou excluir tabelas do banco online para reproduzir a etapa inicial do tutorial.
- Completar mensagens de validação em português se quisermos cobrir também os erros
  padrão do Pydantic, além da demonstração de campo curto já atendida.
- Manter registrada a diferença de localização da comparação de dono entre service
  e repository, junto das diferenças de contratos já identificadas nos encontros anteriores.

### Correções autorizadas após a revisão do Encontro 07

Os três pontos acima foram corrigidos na cópia local:

- A revisão f7b92e2feb71 agora acrescenta departamento permitindo null, preenche
  as linhas antigas com **Não informado** e só então aplica NOT NULL. Não há valor
  padrão permanente; o cadastro continua exigindo departamento. A identificação da
  revisão foi mantida para não criar uma corrente alternativa. Bancos que já a
  registram como aplicada não executam o script novamente e mantêm seus valores.
- EquipamentoRepository.buscar consulta somente pelo id. EquipamentoService.buscar
  compara dono_id com o usuário autenticado e levanta EquipamentoNaoEncontrado
  tanto para ausência quanto para propriedade diferente ou nula. Editar e excluir
  continuam passando por essa verificação; listar continua filtrando por dono no SQL.
- app/validacao.py traduz os erros de requisição na fronteira HTTP; main registra
  o handler de RequestValidationError. Preserva 422, detail, loc e msg utilizados pelo
  Flutter, mantém as mensagens dos field_validator e traduz limites, campos ausentes,
  tipos, e-mail e JSON inválido. A resposta não repete a entrada nem o contexto interno,
  evitando incluir senhas e objetos de exceção.
- DTI permanece único no sistema inteiro. Não foram adicionados módulos, papéis
  de usuário nem regras novas de edição/exclusão por situação.

Validação das correções:

- tests/test_migracoes.py cobre criação do zero, atualização a partir das revisões
  inicial e com dono com equipamentos existentes, preservação de dados e propriedade,
  downgrade/reaplicação e execução de upgrade head em banco já atualizado.
- tests/test_validacao.py cobre português no POST/PATCH, campo ausente, tipo incorreto,
  limite máximo, id inválido, JSON malformado e validação do cadastro sem repetir senha.
- tests/test_service.py cobre a recusa de consulta/edição/exclusão de equipamento
  alheio ou sem dono, mesmo quando o repository devolve o objeto, sem fazer gravações.
- Suíte completa: **55 passed, 36 subtests passed**. Python 3.14.8; as dependências
  do poetry.lock foram instaladas somente em .test-deps, fora do Git e do Docker.
  Conferidos os módulos carregados: FastAPI 0.141.1, SQLAlchemy 2.0.52,
  Pydantic 2.13.5, pytest 9.2.0 e Alembic 1.20.0.
- SQL do histórico gerado para PostgreSQL em modo offline, confirmando preenchimento
  antes do NOT NULL. Isso não substitui uma execução em PostgreSQL real; o Neon
  não foi acessado ou alterado. Permanece um aviso de descontinuação do TestClient/httpx.
- Conferência estática confirmou consultas/gravações nos repositories e ausência
  de HTTPException/status_code nos services. O frontend não foi alterado nem executado;
  o formato das respostas que ele consome foi preservado.
- Alterações ainda locais, sem commit, push ou publicação. Os três pontos do
  Encontro 07 estão resolvidos; as diferenças anteriores de schemas no service,
  montagem de Token e agrupamento de handlers seguem registradas para a revisão geral.

## Encontro 08

Fonte: "O app nasce: Flutter, as telas de entrada e o login de verdade",
apresentação e tutorial de vinte e dois passos.

Requisitos explícitos:

- App Flutter em frontend/, com main.dart, screens/, services/, repositories/,
  models/, pubspec.yaml e testes de telas; retirar o teste do contador inicial.
- main.dart monta as dependências. Tela pede ao service; service pede ao repository;
  só o repository usa HTTP e converte JSON. Tela não lê o token nem conhece a URL.
- Model Usuario representa id, nome e email devolvidos por UsuarioPublico, com fromJson.
- Login com e-mail e senha, senha oculta, botão Entrar e acesso à tela de cadastro.
  Cadastro apresenta nome, e-mail, senha e dica de pelo menos seis caracteres.
- Layout do exemplo usa largura máxima de 400, espaçamento e SingleChildScrollView
  para janelas baixas; os links precisam caber em telas estreitas.
- Login com estado de carregamento/erro, TextEditingController, setState, async/await,
  verificação de mounted e dispose dos controllers. Desabilitar o botão durante o pedido.
- Campo vazio é recusado no service antes da rede. Falha de conexão e credenciais
  inválidas geram ErroDeLogin com mensagem visível.
- Repository envia formulário username/password a POST /usuarios/login e lê o token;
  GET /usuarios/eu envia Authorization: Bearer e devolve um model Usuario.
- Service mantém o token. Tela inicial mostra nome/e-mail reconhecidos pela API;
  login sai da pilha ao entrar; sair limpa a sessão e retorna ao login.
- CORS configurado no main.py da API para o app no navegador, métodos e cabeçalhos,
  incluindo Authorization. A aula usa as origens locais com porta variável.
- Testes com MockClient passando pela tela/service/repository: campos das telas,
  login correto, login errado, navegação ao cadastro, campos vazios sem rede e token guardado.
- flutter analyze, flutter test e instruções de execução no README.
- O cadastro real pelo app e o gerenciamento de estado são conteúdos seguintes.
  O exemplo tem link Esqueci a senha com função vazia; não implementa recuperação de senha.

Conferência do projeto:

- Estrutura por camadas e pacote http presentes. Nenhuma tela importa HTTP,
  dart:convert ou repository; HTTP/JSON ficam nos repositories. As telas não leem token.
- UsuarioModel.fromJson corresponde à resposta pública. AuthService verifica campos
  vazios, pede login, consulta /usuarios/eu, guarda token/usuário e traduz falhas.
- LoginScreen usa StatefulWidget, controllers, loading, botão desabilitado, mounted
  e dispose; erros aparecem por SnackBar compartilhado. Cadastro apresenta os três
  campos e a regra da senha. HomeScreen mostra nome/e-mail da sessão.
- O projeto já usa Provider, rotas nomeadas e persistência da sessão, antecipando aulas
  seguintes. A busca de /usuarios/eu acontece no AuthService durante entrar/restaurar,
  antes de abrir a Home, em vez de no initState da tela inicial do exemplo.
  Essas diferenças preservam o fluxo e não exigem regressão ao estado intermediário.
- O link do cadastro funciona; cadastro real e logout já funcionam. Não criar um
  módulo de recuperação de senha só para reproduzir o link provisório do exemplo.
- CORS no main está na localização expressamente usada pela aula; não é uma
  pendência de separação de camadas. A origem HTTPS adicional vem de ENDERECO_DO_APP.
- A URL da API vem de String.fromEnvironment('API_URL'), com localhost apenas como
  padrão local. O build publicado deve definir a origem HTTPS da API, conforme o README.
- Diferença encontrada inicialmente: o cadastro já tinha rolagem e maxWidth 400; o login usava
  apenas Padding e Column, sem rolagem, sem limite de largura e sem keyboardType
  de e-mail. O ajuste autorizado abaixo resolveu essa diferença.
- A validação local de e-mail no cadastro continua pendente das aulas de cadastro
  e formulário. O Encontro 08 trabalha primeiro o login, não exige esse cadastro integrado.

Verificação executada nesta revisão:

- Flutter 3.47.6 e Dart 3.13.5, conforme as versões do projeto.
  flutter pub get --offline resolveu as dependências já em cache.
- flutter test --no-pub: **60 testes passaram**. Cobrem o login e as evoluções já
  existentes de sessão, CRUD, filtros, navegação e feedback, com rede simulada.
- flutter analyze --no-pub falhou no protocolo de comunicação do SDK com seu servidor
  de análise, ao enviar o caminho com acentos. A fonte local do Flutter usa
  message.length no Content-Length, que difere dos bytes UTF-8 nesse caminho.
  Foi usado o analisador direto do mesmo Dart SDK: dart analyze terminou com
  **No issues found!**. Não houve alteração ou atualização do SDK.
- flutter build web --no-pub com
  --dart-define=API_URL=https://progweb3-estoque-api.onrender.com concluiu com sucesso.
  A URL HTTPS foi conferida no JavaScript compilado. O build gerado ficou em
  frontend/build/web e não foi publicado.
- CORS verificado localmente com TestClient e ENDERECO_DO_APP configurado para
  https://progweb3-estoque-app.onrender.com: preflight POST do login e PATCH de
  equipamento retornaram 200 permitindo a origem; uma resposta 401 protegida
  também manteve Access-Control-Allow-Origin correto. Não houve chamada à API online.
- Diagnóstico temporário de widget em viewport 360x320 confirmou:
  **A RenderFlex overflowed by 150 pixels on the bottom** na LoginScreen.
  O teste capturou essa exceção para confirmar a falha e foi removido depois;
  não integra os 60 testes de aceitação. O código de execução não foi alterado.
- O login ainda usa mensagem de conexão mencionando uvicorn, copiada do exemplo
  local; para a interface publicada, preferir uma frase sobre o servidor disponível
  quando revisarmos o feedback. Não expor instruções de infraestrutura ao usuário final.
- O app e o banco publicados não foram acessados ou modificados nesta etapa.

### Correção autorizada do layout do login

- LoginScreen usa Center, SingleChildScrollView e Container com maxWidth 400 e
  padding de 24 pixels. A Column ocupa apenas a altura do conteúdo, sem flex que
  dependa de altura limitada, e os campos se estendem dentro da caixa.
- O campo de e-mail usa TextInputType.emailAddress. Autenticação, sessão,
  navegação, requisições HTTP e regras de negócio não foram alteradas.
- frontend/test/login_layout_test.dart acrescenta dois testes permanentes.
  Antes da correção, falharam por transbordamento na janela baixa e por largura
  de 1248 pixels na tela ampla. Depois, passaram com login real entre as camadas
  usando API simulada, rolagem em 360×320 e acesso ao cadastro em 1280×800.
- Suíte completa Flutter: **62 testes passaram**. dart analyze: **No issues found!**.
  Formatação dos dois arquivos verificada, sem alterações pendentes do formatador.
- Build web regenerado com sucesso após o ajuste, usando
  --dart-define=API_URL=https://progweb3-estoque-api.onrender.com.
  O resultado está em frontend/build/web, ainda sem publicação.

A pendência de layout do Encontro 08 está resolvida na cópia local. A compilação
de produção e o CORS são conferidos localmente; a validação final deve repetir
login, identidade, isolamento, CRUD, busca, recusas e logout no sistema publicado,
com as alterações efetivamente enviadas. Naquela etapa, a publicação/validação online
ainda estava pendente; ela foi concluída após a correção do Encontro 09, conforme abaixo.

## Encontro 09

Fonte: "Navegação e estado: rotas nomeadas e Provider", apresentação e tutorial
de vinte e dois passos, fornecidos pelo usuário em texto colado.

Requisitos explícitos:

- AppRoutes em routes.dart reúne os nomes; a tabela no main.dart liga os nomes
  às telas. A navegação deixa de construir e importar a tela de destino.
- pushNamed empilha (cadastro e botão da tela inicial); pushReplacementNamed
  substitui o topo (login e troca de seção no menu); pushNamedAndRemoveUntil
  com predicado false limpa a pilha ao sair.
- RotaProtegida decide entre tela interna e login. Login/cadastro são públicos;
  telas internas são protegidas. O guarda da interface não substitui a API protegida.
- Service da sessão estende ChangeNotifier e guarda token/usuário; logado depende
  dos dois. Entrar e sair atualizam o estado e chamam notifyListeners.
- ChangeNotifierProvider fica acima do MaterialApp. Nenhuma tela recebe sessão
  pelo construtor. read executa ações; watch no build acompanha mudanças.
- Estado local, como carregamento, erro e controllers, continua na tela com setState.
  HTTP/JSON continuam apenas nos repositories, sem interfaces nos services.
- AppDrawer compartilhado mostra nome/e-mail via watch, navega pelas rotas e sai
  apagando a sessão e a pilha. Perfil mostra os dados da sessão já carregados.
- Testes com MockClient cobrem guarda sem sessão, redraw pelo watch, avisos do
  service, menu/perfil e logout com canPop falso, além do login da aula anterior.
- README explica rotas, guarda e sessão. No estágio didático desta aula, token
  está só na memória e F5 encerra a sessão; persistência fica para encontro seguinte.
- Telas ainda sem conteúdo podem ser lugares reservados. Não exige concluir
  novos módulos de negócio nem recuperação de senha neste encontro.

Conferência do projeto:

- AppRoutes e tabela de rotas presentes; as rotas internas, incluindo detalhe e
  formulário, passam por RotaProtegida. Login e cadastro permanecem públicos.
- Login substitui a rota; botão da Home empilha a lista; menu substitui a seção;
  logout aguarda apagar o token, limpa memória, notifica e remove a pilha.
- AuthService cumpre o papel do SessaoService do exemplo: é ChangeNotifier,
  usa token/usuarioAtual, e só considera logado quando ambos existem.
- Provider acima do MaterialApp, read nas ações e watch no guarda, Home, Perfil e
  Drawer; nenhuma tela recebe sessão pelo construtor. Estado de formulário e
  carregamento continua local. Camadas HTTP preservadas.
- ChangeNotifierProvider.value é coerente com o objeto criado e restaurado antes
  do runApp. A própria aula usa .value ao fornecer uma sessão já existente nos testes.
- initialRoute é inicio, protegido pelo guarda. Isso permite entrar direto com
  sessão restaurada; sem sessão aparece login. A persistência existente antecipa
  conteúdo seguinte e não será retirada só para reproduzir F5 do exemplo intermediário.
- Perfil e menu mostram o mesmo usuário obtido de GET /usuarios/eu. Movimentações
  continua provisório; esta aula permite telas reservadas, sem exigir esse módulo.
- README já explicava persistência e recebeu a explicação dos nomes das rotas,
  guarda, Provider, read/watch e pilha, preservando o comportamento real do app.

Diferença de organização identificada na análise:

- EquipamentoScreen e FormularioScreen ainda importam ProdutosScreen e a retornam
  diretamente quando faltam argumentos ou o formulário é aberto como primeira rota.
  A navegação normal usa os nomes corretamente e esse retorno já tem testes,
  mas a aula propõe concentrar a montagem das telas no main.dart, sem imports
  entre screens. Uma eventual correção deve centralizar essa decisão na composição
  das rotas e preservar o retorno seguro à listagem. A correção autorizada abaixo
  resolveu esse ponto depois da análise.

Verificação:

- Executado flutter test test/screens_test.dart --no-pub --reporter expanded:
  **23 testes passaram**, com HTTP/armazenamento simulados. Incluem guarda,
  menu/perfil, logout limpando pilha e token, watch e contagem de notifyListeners.
- A última suíte completa continua sendo a do ajuste do Encontro 08: 62 testes,
  análise sem problemas e build web concluído. Não foram repetidos nesta análise;
  código de execução e testes não foram alterados, apenas documentação.
- Não houve publicação nem acesso ao banco ou app online. A prova com mocks
  não substitui a validação no sistema publicado.

### Correção autorizada da composição das rotas

- O main.dart agora decide mostrar ProdutosScreen quando o detalhe não recebe
  um id inteiro ou quando o formulário é a primeira rota, sem uma tela anterior
  que possa receber o resultado do salvar. As duas decisões continuam dentro
  de RotaProtegida, preservando a exigência de sessão.
- EquipamentoScreen exige um id inteiro no construtor e cuida apenas do detalhe.
  FormularioScreen cuida apenas de criar/editar. Nenhuma screen importa outra screen;
  as instâncias das telas de destino ficam na tabela de rotas do main.dart.
- Mantidos os testes existentes de formulário como primeira rota, detalhe sem
  argumentos, guarda sem sessão e fluxos de criar/editar/excluir com resultado.
  Apenas o comentário do helper isolado de formulário foi atualizado.
- Suíte completa Flutter: **62 testes passaram**. Analisador Dart: **No issues found!**.
  Build web concluído com API_URL=https://progweb3-estoque-api.onrender.com.
- Comparação com o GitHub confirmou a branch main em
  edc76ee7070c2e302c317b776ca2cc74e3eb5764 e as correções anteriores ainda locais.
  Há acesso de escrita ao repositório Gabriel-de-Souza-Prado/controle_estoque_web_tcc.
- A conexão Render não tem workspace selecionado e lista My Workspace e
  WEB III - ESTOQUE. A ferramenta exige confirmação do workspace pelo usuário;
  o usuário confirmou WEB III - ESTOQUE e proibiu alterações no gestati-demo,
  seu TCC pronto, e nos recursos do My Workspace. Somente os serviços
  progweb3-estoque-app e progweb3-estoque-api foram identificados no workspace
  autorizado. Ambos usam o repositório confirmado e a branch main; a publicação foi
  concluída conforme o registro abaixo.

### Publicação e validação real online — 29/11/2026

- Correções dos Encontros 01, 07, 08 e 09 enviadas pela branch
  correcoes/encontros-01-a-09 e integradas pelo
  [Pull Request #8](https://github.com/Gabriel-de-Souza-Prado/controle_estoque_web_tcc/pull/8).
  Commit publicado: acd07bbaec6dcce04562eb41606d768154357d14.
- Antes de publicar, a suíte da API passou novamente: **55 testes e 36 subtestes**,
  com dependências do poetry.lock. Permanece apenas o aviso conhecido do TestClient/httpx.
  Flutter: **62 testes**, análise Dart sem problemas e build web com API_URL HTTPS.
- Após o merge, os históricos e eventos não mostraram novos builds/deploys;
  foi necessário iniciar a publicação manual dos dois serviços existentes,
  sem mudar configurações, criar infraestrutura ou atuar em outro workspace.
- API progweb3-estoque-api: deploy dep-dc67tou8bjmc739pq5m0, **live** às
  16:38:16 de Brasília. App progweb3-estoque-app: deploy dep-dc67tr68bjmc739pqaj0,
  **live** às 16:38:36. Ambos apontam para o commit publicado acima.
- Logs da nova instância da API confirmaram Alembic com PostgresqlImpl e
  Application startup complete. O startup executa upgrade head antes do Uvicorn.
  Não foram executados downgrade, backfill forçado ou atribuição de donos no Neon.
- Validação pela API pública, com duas contas sintéticas: cadastro 201, login e
  identidade 200, senha incorreta/ausência de token 401, criação 201 com dono do
  token apesar de dono_id forjado, lista/busca isoladas, GET/PATCH/DELETE alheios
  404, edição parcial preservando dono/departamento, DTI duplicado 409,
  manutenção sem observação 400, limite de modelo 422 em português sem input/ctx,
  exclusão própria 204 e consulta posterior 404. CORS confirmou a origem HTTPS
  inclusive nas recusas e no preflight de PATCH.
- O verificador inicialmente tentou interpretar o texto OK do preflight como JSON;
  a leitura foi corrigida e a verificação CORS concluída. Era um problema do
  script de verificação, sem alteração necessária na aplicação.
- Validação no navegador com o app publicado: novo layout do login, autenticação,
  usuário no menu/perfil, restauração após F5, detalhe sem argumentos mostrando
  lista, formulário como primeira rota após F5 mostrando lista, criação, busca por
  DTI, consulta, edição, manutenção sem observação recusada na tela, correção e
  salvamento. Diálogo de exclusão aberto e cancelado, preservando o equipamento;
  a exclusão efetiva e o 404 posterior foram verificados pela API.
- Logout mostrou Sessão encerrada, o voltar não reabriu dados, e acesso direto
  a /perfil sem sessão mostrou login. Em viewport 360×320, a rolagem tornou botão
  e link de cadastro acessíveis, sem transbordamento. Viewport restaurado ao final.
- Todos os equipamentos criados pela verificação foram removidos e a conta usada
  no navegador ficou com lista vazia. Permanecem somente duas contas sintéticas
  de verificação, sem equipamentos, pois a API não tem exclusão de contas.
  Nenhuma senha ou token de teste foi incluído na documentação/repositório.
- Nenhum erro no console do navegador ou nos logs de aplicação da API na janela
  verificada após o deploy. gestati-demo e os recursos do My Workspace não foram
  acessados nem alterados.

As pendências de organização das rotas, publicação e validação online desta etapa
estão resolvidas. A revisão das aulas seguintes continua necessária para os pontos
de cadastro/formulário e demais diferenças já registradas.

## Encontro 10

Fonte: "Cadastro pelo app e a sessão guardada", apresentação e tutorial de
dezesseis passos, com meta no passo 13. Material fornecido por texto colado.

Requisitos explícitos da meta:

- Cadastro usa as mesmas camadas do login: tela → service → UsuarioRepository
  → API. POST /usuarios/ envia nome, email e senha em JSON com Content-Type
  application/json; somente 201 é sucesso. Os campos seguem UsuarioCriar da API.
- Service recusa campos vazios antes da rede, cria a conta e reaproveita entrar.
  A tela abre inicio limpando a pilha; não pede a senha novamente após criar conta.
- RecusaDaApi leva código/frase do repository ao service; 409 ganha frase amigável
  de e-mail repetido e 422 mostra campo/mensagem do detail. Conta criada com falha
  no login automático recebe orientação para tentar pelo login.
- Tela de cadastro tem controllers, dispose, carregamento, botão desabilitado,
  async/await, mounted, erro visível em vermelho e link Já tenho conta.
- TokenRepository concentra SharedPreferences, chave token, ler/salvar/apagar.
  No navegador, o pacote guarda em localStorage como flutter.token. Não guardar senha.
- Ao entrar, guardar token/usuário na memória, persistir o token com await e notificar.
- main assíncrono chama ensureInitialized, cria/restaura a sessão antes do runApp,
  fornece a instância existente com ChangeNotifierProvider.value e abre inicio,
  que continua protegido pelo guarda.
- Restaurar sem token não chama a API. Com token, consultar GET /usuarios/eu com
  Bearer antes de considerá-lo válido. Token recusado com 401 é removido; sem resposta
  da API, manter o token guardado, abrir login e tentar restaurar na próxima abertura.
- Logout aguarda apagar o token, limpa token/usuário da memória, notifica e limpa
  a pilha. F5 depois do logout não restaura a sessão.
- Testes usam MockClient e SharedPreferences.setMockInitialValues. A aula termina
  com 22 testes, incluindo cadastro automático/recusas e persistência/restauração/logout.
- README documenta cadastro, recusas, TokenRepository, restauração antes da abertura
  e logout. Entrega na plataforma já confirmada pelo usuário.
- Conceito para explicar: sair apaga as cópias locais, sem avisar a API. Uma cópia
  anterior do JWT continua válida até expirar; a aula não implementa revogação no servidor.

Conferência do projeto:

- UsuarioRepository.cadastrar, AuthService.cadastrar e CadastroScreen já seguem
  esse fluxo. JSON/HTTP ficam no repository; service trata campos vazios, cadastro,
  login automático e recusas; tela mostra erro em vermelho e conserva os campos.
- Campos, helper de senha mínima, teclado de e-mail, rolagem e maxWidth 400 presentes.
  mounted também é verificado no tratamento de erro, além do sucesso.
- AuthService.logado exige token e usuarioAtual, uma condição mais completa que
  o token isolado do exemplo. A identidade já vem de /usuarios/eu.
- TokenRepository e SharedPreferences presentes; senha não é persistida. main,
  Provider.value, initialRoute inicio, guarda e logout assíncrono correspondem ao
  código final desta aula. As diferenças antecipadas no Encontro 09 estão confirmadas.
- restaurar apaga somente em RecusaDaApi com status 401. A apresentação distingue
  token inválido de API indisponível; o código colado do tutorial, no entanto, apaga
  em qualquer RecusaDaApi. Manter nossa distinção: um 500 não comprova token inválido.
- API já traduz os erros 422 para português, conforme correção do Encontro 07.
  Não voltar às mensagens inglesas do exemplo desta aula. O repository preserva
  campo/mensagem; os testes atuais ainda têm um exemplo de 422 simulado em inglês,
  que testa o repasse genérico. A tradução real é coberta no backend.
- README já descrevia cadastro automático e persistência; recebeu a explicação
  explícita de POST /usuarios/, recusas e distinção entre 401 e indisponibilidade.
- Nenhuma correção obrigatória nova para a meta deste encontro foi encontrada.

Pendências identificadas na análise, corrigidas após autorização abaixo:

- Continua a pendência do Encontro 01: validar no app nome mínimo, e-mail malformado
  e senha curta antes do envio. Este Encontro 10 usa TextField e confere apenas
  vazios no service, deixando os demais casos à API de propósito. Isso não elimina
  o requisito geral do Encontro 01; acompanhar a aula de formulário/validação.
- A frase de falha de conexão ainda menciona uvicorn, como no exemplo local.
  Para o app publicado, permanece a melhoria de feedback já registrada no Encontro 08.
- A listagem aparece explicitamente como "Fora da meta". Nosso app já lista
  equipamentos por dono, com carregamento, erro/nova tentativa, lista vazia e filtros.
- O extra menciona voltar ao login após 401 da listagem. Hoje EquipamentoService
  transforma RecusaDaApi em mensagem e mantém AuthService logado; se o token vencer
  com a tela aberta, a tela mostra o erro e não encerra automaticamente a sessão.
  O guarda acompanha a memória da sessão, sem validar o token por si só. Registrar
  essa diferença opcional para a revisão da listagem; não confundir com restaurar,
  que já remove token recusado ao reabrir. A correção autorizada está descrita abaixo.

Evidências e limites:

- Conferidos os 23 testes existentes de screens_test.dart: incluem os 22 casos
  da aula e um adicional para API sem resposta mantendo o token. Verificados
  assertions de cadastro, 409/422, token salvo, restauração sem rede quando vazio,
  restauração válida, token recusado removido, notificações e logout apagando a cópia.
- Esses testes e a suíte completa passaram na etapa anterior, com o mesmo código:
  **62 testes Flutter**, análise Dart sem problemas e build web concluído.
  Não houve alteração de código de execução/testes nem repetição da suíte nesta análise.
- A publicação do commit acd07bb e a validação online da etapa anterior continuam
  registradas acima: cadastro/login pela API; login, perfil, F5 e logout no navegador.
  Cadastro com entrada automática pela interface é coberto pelos widgets com rede
  simulada; não foi executado novamente no navegador nesta análise.
- Nesta etapa, alterados somente README, AGENTS.md e este registro local. Não houve
  novo deploy, edição de localStorage, interrupção da API ou alteração de dados online.

### Correções autorizadas após o Encontro 10

- AuthService.cadastrar agora apara nome/e-mail, recusa vazios, nome com menos de
  dois caracteres, e-mail sem formato básico válido e senha com menos de seis
  caracteres antes de qualquer HTTP. O formato confere um @, domínio com ponto
  e ausência de espaços/pontos vazios no domínio; EmailStr da API continua sendo
  a validação definitiva. Não foi adicionado pacote ou repetida a unicidade do banco.
- A contagem usa runes.length para contar caracteres Unicode como Python, em vez
  de contar unidades UTF-16. A senha não é aparada; espaços fazem parte da credencial.
  O login apara somente o e-mail, incluindo o reaproveitado pelo cadastro automático.
- CadastroScreen mantém os campos e mostra ErroDeCadastro em vermelho, com botão
  reabilitado. As validações ficam no service, sem HTTP/JSON nas telas.
- EquipamentoService trata 401 no caminho compartilhado de listar, buscar, criar,
  atualizar e excluir: aguarda AuthService.sair, que apaga a cópia persistida e a
  memória e notifica. RotaProtegida reage e mostra login. Nenhum Navigator ou widget
  foi adicionado ao service; API, token JWT e regras de acesso por dono permanecem iguais.
- Só encerra se o token recusado ainda for o da sessão atual; uma resposta atrasada
  de uma conta/sessão anterior não deve apagar o login feito depois. Rede/500 não
  encerram sessão, e a restauração preserva a distinção existente entre 401 e falha de rede.
- Login, cadastro e equipamentos usam a mensagem de conexão: "Não consegui conectar
  ao servidor. Tente novamente em instantes.", sem citar uvicorn ou instruções de operação.
- Removida a simulação antiga de senha curta em inglês. A recusa 422 da API continua
  testada em português por resposta explícita com dados que passaram na validação local.
- Dez testes novos: cadastro inválido sem HTTP (incluindo Unicode e e-mail malformado),
  erro visível e campos preservados, normalização sem alterar senha, repasse de 422,
  mensagem de conexão, 401 nas cinco operações, preservação em rede/500, 401 atrasado
  e widgets da listagem/formulário voltando ao login e recusando reabrir a lista sem sessão.
- Suíte completa Flutter: **72 testes passaram**. dart analyze: **No issues found!**.
  Código e testes formatados. Build web de produção concluído com API_URL HTTPS.
- Alterações restritas ao Flutter e à documentação; o backend não foi alterado,
  e sua última execução continua com 55 testes e 36 subtestes aprovados.
  Publicação e verificação online desta correção concluídas conforme abaixo.

### Publicação das correções do Encontro 10

- [PR #10](https://github.com/Gabriel-de-Souza-Prado/controle_estoque_web_tcc/pull/10)
  integrado à main no commit 23e150e969da174ec63a5f621eb1de7ccd20b98b.
  Apenas o frontend recebeu deploy manual, pois não apareceu build automático.
- App: deploy dep-dc689mec6qcc73bdnk0g, **live** em 29/11/2026 às 17:03:53
  de Brasília. A API permaneceu no deploy anterior, sem mudanças de código/configuração.
- No navegador publicado: nome de um caractere, e-mail sem ponto no domínio e
  senha de três caracteres mostraram as novas recusas locais, com campos preservados
  e botão Cadastrar novamente disponível. E-mail já existente mostrou a recusa da API.
- Cadastro válido pela interface criou a conta sintética Verificacao Aula Dez e
  entrou automaticamente, mostrando nome/e-mail e Conta criada. F5 restaurou a sessão;
  Sair e novo F5 mantiveram o login. Nenhum erro no console na conferência final.
- A conta sintética permanece sem equipamentos. Nenhuma senha/token foi salva
  na documentação. gestati-demo e recursos do My Workspace não foram acessados.
- O retorno em 401 durante operações foi verificado pelos testes de service e
  widgets com respostas HTTP simuladas. Não houve expiração forçada de JWT,
  mudança da chave do servidor nem interrupção do serviço publicado para provocar falhas.

## Encontro 11

Fonte: "A listagem e o detalhe, com os dados de verdade", apresentação e tutorial
de quatorze passos, com meta no passo 11, fornecido por texto colado.

Requisitos explícitos:

- Model da entidade com campos do contrato público e fromJson; repository faz
  GET da lista e GET por id com Bearer, verifica 200, converte JSON em models e
  lança RecusaDaApi nas recusas. A identidade continua determinada pela API.
- Service recebe repository e sessão, obtém o token, traduz recusas/falhas de rede
  e devolve dados. Não é ChangeNotifier e não guarda estado visual/lista.
- Compor ambos os services acima do MaterialApp; registrar rota nomeada e protegida
  do detalhe. Só o id inteiro vai nos arguments; a tela busca o registro atual na API.
- Lista StatefulWidget cria e guarda o Future uma vez no initState, com context.read;
  não fazer HTTP nem recriar pedidos no build. Tentar de novo usa setState e troca o Future.
- FutureBuilder confere nesta ordem: esperando, erro, vazio, lista. Carregando tem
  indicador; erro tem frase e Tentar de novo; vazio é mensagem amigável, sem erro;
  lista é construída por linhas ListTile e cada toque abre o detalhe pelo nome.
- Detalhe busca por id ao nascer, com carregamento/erro/nova tentativa/dados atuais.
  404 é erro, não lista vazia. Voltar ao registro anterior não refaz a lista sozinho.
- F5 no detalhe perde arguments e mostra lista. Id no endereço é explicado como
  alternativa; o tutorial não exige introduzir URL dinâmica neste encontro.
- Testes de lista, vazio, erro de rede e nova tentativa, carregamento com Completer,
  detalhe por id, 404, F5, contrato dos repositories e tradução de erros no service.
  O roteiro termina com 32 testes. README explica lista, estados e busca do detalhe.
- Status por ícone e RefreshIndicator são sugestões "Fora da meta", não obrigatórias.
  Adaptar campos/rotas/textos ao controle de equipamentos, sem criar módulos de biblioteca.

Conferência e correção:

- EquipamentoModel, EquipamentoRepository e EquipamentoService atendem ao fluxo.
  O repository concentra HTTP/JSON e os filtros; o service usa a sessão e traduz
  recusas, incluindo o encerramento em 401 corrigido após o Encontro 10.
- Os dois providers já ficam acima do MaterialApp. Provider aninhado e o
  MultiProvider do exemplo têm a mesma função de composição neste projeto.
- ProdutosScreen guarda o pedido no initState (com Future.microtask), e o
  FutureBuilder prioriza waiting antes de hasError. Usa ListView.separated, que
  constrói as linhas sob demanda e acrescenta divisores. Tem os quatro estados.
- EquipamentoScreen recebe id inteiro e busca novamente a API. Lista envia só
  equipamento.id nos arguments. O retorno só atualiza a lista quando edição ou
  exclusão devolve true; a seta de voltar sem alterações preserva a lista anterior.
- O tutorial retorna a lista de dentro do detalhe sem id, importando outra screen.
  Nosso retorno já está no main.dart, preservando a centralização do Encontro 09,
  com comportamento equivalente e sem voltar a importar telas entre si.
- Status já aparece como texto na lista. Não foi adicionado RefreshIndicator nem
  ícone específico por status só para cumprir uma sugestão opcional.
- Faltavam provas específicas do carregamento e do 404 com repetição no detalhe.
  Novo frontend/test/listagem_detalhe_test.dart cobre espera → erro de rede → nova
  espera → dados, e detalhe 404 → 404 repetido → espera → dados atuais → voltar,
  conferindo Bearer, id, um único pedido da lista e erro anterior oculto durante a espera.
- O segundo teste falhou no código anterior: ErroDeEquipamentos escapou como erro
  assíncrono não tratado ao repetir um 404 rápido, antes do FutureBuilder reconstruir
  e acompanhar o novo pedido. Não era falha da API nem dos dados usados no teste.
- EquipamentoScreen.tentarDeNovo agora registra pedido.ignore(), como a lista já
  fazia. Isso trata o intervalo anterior ao rebuild; o Future e o erro continuam
  disponíveis para o FutureBuilder exibir normalmente. Mantido o teste de regressão.
- Após a correção: **74 testes Flutter passaram**; dart analyze sem problemas;
  arquivos formatados. Build web com API_URL HTTPS concluído; publicação do ajuste
  final concluída conforme abaixo.

### Publicação e conferência online do Encontro 11

- [PR #11](https://github.com/Gabriel-de-Souza-Prado/controle_estoque_web_tcc/pull/11)
  integrado à main no commit 7278304d1ec18b97e335b5571d798533c11a3427.
  App: deploy dep-dc68f84ipgvc73c4m480, **live** em 29/11/2026 às 17:15:46
  de Brasília. Publicação manual somente do frontend, sem mudança na configuração
  da API/Neon e sem atuação em gestati-demo ou no My Workspace.
- Conferência no app publicado com a conta sintética do Encontro 10 e um único
  equipamento criado para esta prova: lista mostrou o registro, depois o modelo foi
  alterado pela API enquanto a lista permanecia aberta. Ao tocar na linha antiga,
  o detalhe mostrou o modelo atualizado, comprovando a nova busca pelo id.
- Ao voltar sem edição pela interface, a lista manteve o modelo anterior, como
  explica a aula: o Future da lista não é refeito só por voltar do detalhe.
- O equipamento sintético foi removido pela API. Tocar na linha que ainda estava
  na lista abriu o detalhe com Equipamento não encontrado e Tentar de novo.
  Repetir a consulta manteve o 404 tratado e o botão disponível, sem exceção no console.
- F5 no detalhe devolveu a listagem com Nenhum equipamento cadastrado, mantendo a
  sessão válida. Sair devolveu o login. Nenhum equipamento de teste ficou no banco.
- Carregamento prolongado, falha de rede e recuperação após nova tentativa foram
  verificados com Completer/MockClient nos testes. O servidor publicado não foi
  desligado nem teve sua configuração de segurança alterada para provocar falhas.
- Console do navegador sem exceções na nova tentativa do detalhe e logs da API
  sem registros de nível error na janela conferida após o deploy final.

Os pontos encontrados nos Encontros 10 e 11 estão corrigidos, testados e publicados.

## Continuidade

## Continuidade

Os Encontros 12 em diante ainda não foram fornecidos para esta revisão.
Os Encontros 04–05 confirmaram as responsabilidades de controller, service e repository
e a localização do tradutor HTTP no main. O Encontro 06 confirmou hash, login, JWT,
proteção por Depends e o uso de Usuario como resultado da dependência no controller.
O Encontro 07 confirmou o acesso por dono, o retorno 404 para acesso alheio,
o histórico com Alembic e a busca no banco. A falha da migração de departamento,
a tradução restante e a comparação do dono foram corrigidas e validadas conforme acima.
O Encontro 08 confirmou a arquitetura do frontend e o fluxo de login. O layout do
login foi corrigido e a suíte passou com 62 testes. A publicação/validação online
foi concluída após a correção do Encontro 09.
O Encontro 09 confirmou Provider, rotas nomeadas, guarda, menu e logout. A montagem
direta da listagem em duas telas foi centralizada no main.dart; os 62 testes passaram,
a análise não apontou problemas e o build web foi gerado. As correções estão
publicadas e verificadas no workspace WEB III - ESTOQUE confirmado pelo usuário.
O Encontro 10 confirmou cadastro automático, TokenRepository, restauração antes
do runApp e logout persistido. Validação local do cadastro, feedback de conexão e
retorno ao login por 401 nas operações foram corrigidos, publicados e verificados
após autorização; os 72 testes daquela etapa passaram. O Encontro 11 confirmou
listagem/detalhe e revelou a falha de erro assíncrono na nova tentativa do detalhe;
ela foi corrigida, com 74 testes aprovados, publicada e conferida online conforme
as evidências acima.
Continuar acompanhando as diferenças registradas
sem reorganizar o código antes de considerar o restante do material e as decisões do usuário.
Não presumir que todos os checklists dos documentos antigos representam requisitos já conferidos.
