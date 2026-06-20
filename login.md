# Funcionalidade: Login

## Descrição
Permite que um usuário previamente cadastrado se autentique informando email e senha.

## Regras
- O email deve existir no cadastro.
- A senha informada deve coincidir com a senha cadastrada.
- Em caso de sucesso, retorna o usuário autenticado; caso contrário, retorna `None`.

## Endpoint (fictício)
`POST /login` — corpo: `{ "email": "...", "senha": "..." }`
