# Regras de negócio do controle de equipamentos de TI

Estas regras descrevem o comportamento já implementado no sistema.

- **RN01 — Identificação única:** não pode haver dois equipamentos com o mesmo DTI,
  mesmo quando cadastrados por usuários diferentes. A regra vale no cadastro e na edição.
- **RN02 — Situações permitidas:** um equipamento deve estar em uma destas situações:
  Em Uso, No Estoque, Em Manutenção ou Descartado.
- **RN03 — Justificativa de manutenção:** um equipamento em manutenção precisa
  ter uma observação preenchida. Enquanto continuar em manutenção, essa observação
  não pode ser apagada nem substituída por espaços em branco.
- **RN04 — Equipamentos de cada conta:** cada pessoa só pode ver, editar e excluir
  os equipamentos que cadastrou. O equipamento é vinculado automaticamente à conta
  de quem o cadastrou; o cadastro e a edição não permitem escolher outro dono.
- **RN05 — Uma conta por e-mail:** não pode haver duas contas cadastradas com
  o mesmo endereço de e-mail.

As regras RN01 a RN03 são aplicadas no cadastro e na edição, inclusive quando
a edição envia apenas alguns campos. A RN04 vale para a listagem, a busca,
os filtros, o detalhe, a edição e a exclusão. Registros antigos sem dono ficam ocultos.
A RN05 é aplicada no cadastro de usuários. A numeração destas regras é própria
deste projeto; não precisa coincidir com a numeração do exemplo de biblioteca.

Os limites de tamanho dos campos e a exigência dos campos obrigatórios são
validações dos dados. Eles complementam as regras acima e são conferidos na API;
o formulário de equipamentos também os valida antes de enviar.
No cadastro de usuários, a API exige nome com pelo menos dois caracteres,
e-mail válido e senha com pelo menos seis caracteres.

Na migração que introduz o departamento, os registros anteriores recebem
**Não informado** para preservar os dados. Novos cadastros continuam exigindo
que o usuário preencha o departamento; esse marcador não é um valor padrão do banco.

O escopo atual permite alterar a situação no formulário do equipamento.
Não há regra que impeça excluir um equipamento por estar Em Uso ou Em Manutenção.
As regras de empréstimo do exemplo de biblioteca do professor não se aplicam
automaticamente a este controle de equipamentos.
