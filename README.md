# Sistema de Controle de Estoque de TI

Aplicação para gerenciar equipamentos de TI, com API em FastAPI, interface em Flutter Web e banco PostgreSQL.

## Arquitetura

O projeto usa arquitetura em camadas, com Service Layer e Repository:

- **Frontend:** `screens/` → `services/` → `repositories/` → API.
- **Backend:** `controller.py` → `service.py` → `repository.py` → banco.
- **Models:** representam os dados; no backend, `schemas.py` valida os contratos de entrada e saída e `models.py` mapeia as tabelas.
- **Composição:** `main.dart` conecta os repositórios aos serviços com Provider; `dependencias.py` conecta repositories, services e autenticação no backend; `main.py` registra rotas e tratamentos HTTP dos erros de negócio.

As telas chamam os serviços. Apenas os repositórios do Flutter montam os pedidos HTTP e convertem JSON. O `EquipamentoService` obtém o token no `AuthService`, sem expô-lo às telas de equipamentos. No backend, os controllers recebem os pedidos e um service por injeção de dependência. Os serviços aplicam as regras e recebem repositories, sem sessão de banco ou HTTP. Somente os repositories usam a sessão para consultar e gravar. A raiz `/` redireciona para a interface quando `ENDERECO_DO_APP` está configurada. No ambiente local sem essa variável, ela informa o status da API.

## Requisitos

- Python **3.14**.
- Poetry. A imagem da API usa a versão **2.5.1**.
- Flutter **3.47.6**, com Dart **3.13.5**.
- Edge ou Chrome para executar a interface web.

A API e as migrações ficam na raiz do repositório. A interface fica em `frontend/`. O ambiente local usa SQLite por padrão, e a publicação usa PostgreSQL.

## Rodar no Windows

Na raiz, instale as dependências do backend:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install poetry==2.5.1
.\.venv\Scripts\poetry.exe install --no-root
```

Em um clone ou ZIP novo, crie o `.env` com uma chave de sessão aleatória. Se o arquivo já existir, mantenha a configuração atual.

```powershell
if (-not (Test-Path .env)) {
    .\.venv\Scripts\python.exe -c "from pathlib import Path; import secrets; modelo = Path('.env.example').read_text(encoding='utf-8'); Path('.env').write_text(modelo.replace('SUBSTITUA_POR_UMA_CHAVE_ALEATORIA', secrets.token_hex(48)), encoding='utf-8')"
}
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

A documentação interativa abre em [`127.0.0.1:8000/docs`](http://127.0.0.1:8000/docs). O SQLite guarda os dados em `controle_estoque.db`. Para usar um PostgreSQL local, crie o banco, configure `DATABASE_URL` no formato indicado em `.env.example` e execute as mesmas migrações.

A migração que inclui `departamento` preserva os equipamentos antigos e preenche
esse campo com **Não informado** antes de torná-lo obrigatório. Esse marcador é
usado apenas para o legado: novos cadastros continuam exigindo o departamento.
A revisão `f7b92e2feb71` foi corrigida mantendo sua identificação; se o banco já
registra essa revisão como aplicada, `upgrade head` não a executa novamente nem
altera os departamentos existentes. Não é necessário apagar o banco.

Em outro terminal, na raiz do projeto, rode o Flutter:

```powershell
cd frontend
flutter pub get
flutter run -d edge --web-port 5000
```

Para Chrome, use `-d chrome`. O app fica em [`localhost:5000`](http://localhost:5000). Mantenha a porta fixa para que o navegador reutilize o token salvo. O build local usa a API em `http://127.0.0.1:8000` por padrão.


## Funcionalidades do app

As [regras de negócio](docs/regras-de-negocio.md) descrevem a identificação única
por DTI, as situações permitidas, a justificativa de manutenção, o acesso por dono
e a conta única por e-mail.

O cadastro cria uma conta e faz login. A sessão fica disponível via Provider. O token é persistido pelo `TokenRepository`, com `shared_preferences`; no navegador, ele fica no armazenamento local. Antes de abrir o app, o `AuthService` tenta restaurar a sessão usando `GET /usuarios/eu`. Sair apaga o token. Os tokens vencem após 60 minutos.

O cadastro envia `POST /usuarios/` pelas camadas tela → service → repository;
recusas como e-mail repetido (409) ou campo inválido (422) aparecem na tela.
Antes de enviar, o `AuthService` recusa campos vazios, nome com menos de dois
caracteres, e-mail sem formato básico válido e senha com menos de seis caracteres.
Nome e e-mail são aparados nas bordas; a senha é preservada como foi digitada.
Uma resposta 401 durante uma operação de equipamentos encerra a sessão e o guarda
mostra o login. Falhas de conexão ou respostas 500 preservam a sessão para nova tentativa.
Ao restaurar, uma resposta 401 apaga o token guardado. Se a API estiver indisponível,
o app abre no login e mantém o token para conferir na próxima abertura.

As rotas têm nomes definidos em `frontend/lib/routes.dart`, ligados às telas na
tabela do `main.dart`. As rotas internas passam por `RotaProtegida`: sem sessão,
mostram o login. O `AuthService` fica acima do `MaterialApp`, em um
`ChangeNotifierProvider`; as telas usam `context.read` para executar ações e
`context.watch` para acompanhar a sessão, sem recebê-la pelo construtor.
`pushNamed` abre uma tela sobre a atual; `pushReplacementNamed` substitui a tela
no login e na troca de seção pelo menu. Ao sair, `pushNamedAndRemoveUntil`
limpa a pilha. Recarregar a página tenta restaurar o token salvo e confirmar o
usuário na API antes de mostrar uma tela protegida.
O `main.dart` também trata acessos ao detalhe sem id e ao formulário como primeira
rota, mostrando a listagem protegida. As telas de detalhe e formulário não precisam
importar ou construir outras telas.

O login fica centralizado em uma caixa de até 400 pixels, com rolagem para
janelas baixas e teclado de e-mail no campo correspondente.

A listagem faz `GET /equipamentos/` pelas camadas do app, com Bearer, e mostra
carregando, erro com **Tentar de novo**, lista vazia ou os equipamentos da conta.
O pedido nasce no `initState`, fora do `build`. Tocar numa linha abre a rota
`/equipamento` levando só o id nos argumentos; o detalhe faz
`GET /equipamentos/{id}` para obter os dados atuais. Voltar sem alterações mantém
a lista anterior. Recarregar o detalhe perde os argumentos e mostra a lista protegida.

O app lista, consulta, cria, edita e exclui equipamentos pelas camadas tela → `EquipamentoService` → `EquipamentoRepository`. Os pedidos protegidos enviam `Authorization: Bearer <token>`. O botão **+** abre `FormularioScreen` vazio; **Editar** abre o mesmo formulário preenchido. O formulário envia os campos DTI, modelo, número de série, categoria, status, departamento e observação. A API atribui o id e registra o usuário que cadastrou o equipamento.

A validação acontece nas duas pontas: `Form`, `TextFormField` e seus validadores conferem os campos antes do envio; a API repete as validações e aplica as regras do banco. DTI repetido retorna **409**, campos inválidos retornam **422** e status inválido ou manutenção sem observação retornam **400**. As mensagens da API aparecem na tela, mantendo os dados digitados. As regras valem também para a edição parcial por `PATCH`.

`app/validacao.py` traduz as mensagens de validação para português na camada HTTP,
incluindo campo ausente, limites de tamanho, tipos incorretos e e-mail inválido.
O handler no `main.py` mantém o formato `detail` com `loc` e `msg` lido pelo Flutter,
sem repetir os valores enviados na requisição, como a senha.

**Excluir** pede confirmação com modelo e DTI. Cancelar não envia o pedido. Depois de criar, editar ou excluir com sucesso, a tela fecha com `true`; quem a abriu busca a lista de novo, ou repassa o resultado à lista. A lista vem da API em ordem de modelo e DTI. Ao recarregar a página na rota do formulário sem uma tela anterior, o app mostra a lista.

Cada usuário vê e gerencia apenas os equipamentos que cadastrou. A API obtém a identidade pelo token e restringe a listagem, a busca, os filtros, o detalhe, a edição e a exclusão pelo `dono_id`. Consultar ou alterar um id de outra conta retorna **404**, como um registro inexistente. O cliente não escolhe nem troca o dono pelo JSON. Registros antigos sem `dono_id` ficam fora das consultas; esta mudança não atribui donos a esses registros. O DTI continua único no sistema inteiro. A tela de movimentações ainda é provisória.

Na consulta por id, o repository busca o equipamento e o service compara seu
`dono_id` com o usuário autenticado antes de devolver, editar ou excluir. Na listagem,
o repository aplica o filtro do dono diretamente na consulta ao banco.

### Aula 13 — busca, filtro e avisos

A lista tem o campo **Buscar pelo DTI**. Ao pressionar Enter, o texto é enviado sem espaços nas pontas pelo caminho tela → service → repository → API. A API procura parte do DTI, sem distinguir maiúsculas e minúsculas, usando `ilike` no repository do backend. A pesquisa não filtra uma cópia local da lista. Uma resposta vazia explica o DTI procurado; Enter com o campo vazio volta à lista sem busca.

O chip **Só no estoque** envia `status=No Estoque`. Ele combina com a busca: por exemplo, `GET /equipamentos/?dti=001&status=No+Estoque`. O botão **×** limpa o texto e refaz o pedido, preservando o chip. Desligar o chip remove o filtro de status. Criar, editar, excluir ou tentar novamente mantém a busca e o filtro ativos.

`widgets/aviso.dart` centraliza os `SnackBar`: verde no sucesso e vermelho na falha. Criar e editar mostram **Equipamento salvo**; excluir mostra **Equipamento excluído**. Se a API recusar, a frase detalhada permanece no formulário/detalhe e o aviso informa a falha. Os dados digitados são preservados. Cadastro, login e saída também usam o aviso compartilhado. O aviso de sucesso permanece visível ao voltar para a lista.

### Checklist das seis funcionalidades mínimas

- [x] **Autenticação:** cadastro, login, sessão persistida e rotas protegidas. Prova: sair, tentar abrir a lista sem sessão e entrar novamente.
- [x] **CRUD:** botão +, detalhe, edição e exclusão com confirmação. Prova: criar, editar e excluir um equipamento; conferir a lista após cada ação.
- [x] **Relacionamento com o usuário:** `dono_id` vem do usuário autenticado, nunca de um campo do formulário. Cada conta acessa apenas seus equipamentos. Prova: criar com uma conta, entrar com outra e conferir que o registro não aparece; tentar consultar, editar e excluir o id pela API e receber 404.
- [x] **Validação nas duas pontas:** validadores no formulário e schemas/regras na API. Prova: campo vazio no app, DTI repetido (409) e campo inválido no `/docs` (422); a mensagem aparece sem perder os campos.
- [x] **Busca/filtro:** busca parcial por DTI e chip Só no estoque, feitos pela API. Prova: busca com resultado, busca sem resultado, chip combinado com busca e × para limpar; conferir os parâmetros na aba Network.
- [x] **Feedback visual:** avisos verdes/vermelhos nas ações e estados de carregamento, erro e lista vazia. Prova: salvar, provocar uma recusa e excluir.

### Roteiro da demonstração e entrega

1. Entrar e criar um equipamento, por exemplo DTI `DEMO001`, com status **No Estoque**.
2. Editar o modelo e conferir o aviso verde e a lista atualizada.
3. Buscar `demo`, confirmar o pedido `?dti=demo` no Network e testar `xyz` (nenhum resultado).
4. Limpar a busca com ×. Ligar **Só no estoque**, combinar com a busca e depois desligar o chip. Um equipamento **Em Uso** deve ficar fora do filtro.
5. Tentar cadastrar o mesmo DTI para demonstrar o 409, a mensagem detalhada, o aviso vermelho e os campos preservados.
6. Anotar o id do equipamento, sair e entrar com outra conta. Conferir que ele não aparece na lista nem na busca; pelo `/docs`, tentar consultar, editar e excluir esse id com o token da segunda conta e conferir o 404.
7. Voltar à conta que criou o equipamento. Cancelar uma exclusão e depois confirmar outra; conferir o aviso verde, a atualização da lista e sair.
8. Executar as verificações abaixo. Na entrega, usar o link do mesmo repositório nos campos de backend e frontend.

## Rotas principais

| Operação | Método e caminho |
| --- | --- |
| Cadastrar usuário | `POST /usuarios/` |
| Login | `POST /usuarios/login` |
| Usuário da sessão | `GET /usuarios/eu` |
| Listar equipamentos | `GET /equipamentos/` |
| Buscar equipamento | `GET /equipamentos/{id}` |
| Criar equipamento | `POST /equipamentos/` |
| Editar equipamento | `PATCH /equipamentos/{id}` |
| Excluir equipamento | `DELETE /equipamentos/{id}` |

A listagem da API aceita os filtros opcionais `dti` e `departamento` (busca parcial sem distinguir maiúsculas/minúsculas) e `status` (categoria exata). Os três podem ser combinados. O Flutter usa `dti` e `status`.

## Testes

Os testes rodam sem uvicorn, navegador, PostgreSQL ou `.env`. As dependências de teste estão no grupo `dev` do Poetry.

Na raiz (o backend deste repositório fica aqui, não em uma pasta `backend/`):

```powershell
poetry install --no-root
poetry run pytest
```

Se você seguiu a configuração local acima, também pode usar `.\.venv\Scripts\python.exe -m pytest`.

Em `frontend/`:

```powershell
flutter pub get
flutter test
```

Para conferir apenas os novos arquivos da aula 14:

```powershell
# Na raiz:
poetry run pytest tests/test_endpoints.py
# Em frontend/:
flutter test test/formulario_test.dart
flutter test test/lista_test.dart
```

O backend tem **55 testes**, incluindo os casos de negócio e dois testes da entrada da API, que conferem o redirecionamento para o app e o status local. A fixture `cliente`, em `conftest.py`, cria um SQLite em memória por teste e substitui a conexão da API. Os testes de endpoints criam a conta e fazem login pelas rotas HTTP antes das operações; cobrem busca, CRUD, recusas e isolamento por dono na listagem, nos filtros e no acesso por id. Também conferem que enviar `dono_id` no JSON não permite escolher ou trocar o dono. O PostgreSQL local não é aberto.

`tests/test_migracoes.py` aplica o histórico real do Alembic em arquivos SQLite
temporários: banco vazio, atualização com equipamentos antigos, downgrade e
reaplicação, além de conferir que um banco já atualizado mantém seus departamentos.
`tests/test_validacao.py` verifica as respostas em português e a preservação dos
registros após uma recusa. `tests/test_service.py` verifica a decisão sobre o dono
com um repositório simulado, sem HTTP e sem banco.

O Flutter tem **74 testes**, com HTTP e armazenamento de sessão simulados. `formulario_test.dart` verifica validação sem API; `lista_test.dart` verifica os dados recebidos e a lista vazia; `login_layout_test.dart` verifica login com rolagem em janela baixa e campos centralizados em tela ampla. Os demais testes cobrem autenticação, CRUD, busca/filtro, navegação, avisos, recusas e contratos HTTP.

As duas pontas foram vistas falhando com uma regra temporariamente quebrada e passando após a restauração. Veja a [evidência e os detalhes da aula 14](docs/aula14.md).

## Análise e compilação do frontend

Dentro de `frontend/`:

```powershell
flutter analyze
flutter build web
```

## Encontro 15 — Render e Neon

A API é publicada como Web Service Docker no Render e o Flutter como Static Site. O PostgreSQL fica em um projeto próprio do Neon. O [roteiro completo de publicação](docs/publicacao-render-neon.md) traz os campos de cada tela, os comandos e a prova de funcionamento.

O workspace dedicado desta publicação é **WEB III - ESTOQUE**, com os serviços e as cotas de uso do projeto organizados nesse espaço. O código é mantido no repositório `controle_estoque_web_tcc`.

| Serviço | Configuração |
| --- | --- |
| Neon | Projeto `progweb3-estoque` no plano Free, conexão direta com SSL |
| API no Render | Docker, Root Directory em branco, Dockerfile Path `./Dockerfile`, plano Free |
| Flutter no Render | Static Site, Root Directory em branco, Publish Directory `frontend/build/web` |

Na API, defina `DATABASE_URL` com a URL direta do Neon, usando o prefixo `postgresql+psycopg://` e preservando os parâmetros `sslmode=require` e `channel_binding=require` fornecidos pelo painel. Gere uma `SECRET_KEY` no Render.

No Static Site, configure `API_URL` com a origem HTTPS da API, sem caminho ou barra final, e use este Build Command:

```bash
cd frontend && git clone --branch 3.47.6 --depth 1 https://github.com/flutter/flutter.git sdk && sdk/bin/flutter build web --dart-define="API_URL=${API_URL:?Defina API_URL no Render}"
```

Depois que o app receber seu endereço, adicione `ENDERECO_DO_APP` na API com essa origem HTTPS e faça seu deploy novamente. O contêiner aplica as migrações com Alembic antes de subir o Uvicorn.

O SQLAlchemy verifica as conexões reaproveitadas com `pool_pre_ping=True`, para lidar com conexões encerradas quando o banco fica ocioso. [SQLAlchemy no Neon](https://neon.com/docs/guides/sqlalchemy)

As APIs gratuitas do mesmo workspace do Render compartilham 750 horas mensais. O Neon tem suas próprias cotas gratuitas de armazenamento e computação. [Limites do Render](https://render.com/docs/free) · [Plano do Neon](https://neon.com/pricing)

### No ar

- App — https://progweb3-estoque-app.onrender.com
- API — https://progweb3-estoque-api.onrender.com/docs
- Painel do banco — https://console.neon.tech/app/projects/royal-lake-83000084

O banco PostgreSQL é hospedado no projeto `progweb3-estoque` do Neon, na região AWS N. Virginia. Os serviços do Render pertencem ao workspace **WEB III - ESTOQUE**.

As correções de acesso por dono, validação em português, layout de login e
composição das rotas foram publicadas em **29/11/2026**, pelo
[PR #8](https://github.com/Gabriel-de-Souza-Prado/controle_estoque_web_tcc/pull/8)
(commit `acd07bb`). App e API ficaram `live`; a verificação online cobriu
autenticação, sessão, CRUD, busca, recusas, isolamento entre contas e CORS.
As evidências e os limites de cada verificação estão em
[docs/conferencia-aulas.md](docs/conferencia-aulas.md).

A atualização seguinte do app acrescentou validação do cadastro antes do envio e
encerramento da sessão em 401 ([PR #10](https://github.com/Gabriel-de-Souza-Prado/controle_estoque_web_tcc/pull/10)),
além da correção de nova tentativa no detalhe e seus testes
([PR #11](https://github.com/Gabriel-de-Souza-Prado/controle_estoque_web_tcc/pull/11)).
Versão do app conferida online: `7278304`, publicada em 29/11/2026.
A API permanece em `acd07bb`; seu código não mudou nessa atualização do Flutter.

A API usa o plano Free e pode levar cerca de um minuto para responder após ficar ociosa.

Abrir a raiz da API no navegador também leva ao app. O formulário de login aparece automaticamente para quem ainda está sem sessão.
