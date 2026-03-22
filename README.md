# wsBackend-Fabrica26.1

Este é um projeto Django simples para controlar carros e compradores.

## O que tem no projeto

- App `consultapreco` com modelo `Carro` (marca, modelo, ano, tipo, preço)
- Novo modelo `Comprador` (nome, data de nascimento, idade, e-mail) ligado a um `Carro` com relação 1-para-1
- Configuração básica para admin Django
- Arquivo `Dockerfile` para rodar o projeto em container

## Como rodar local (sem Docker)

1. Crie e ative um ambiente virtual:
   - Windows:
     - `python -m venv venv`
     - `venv\Scripts\activate`
   - Linux/macOS:
     - `python3 -m venv venv`
     - `source venv/bin/activate`

2. Instale dependências:
   - `pip install -r requirements.txt`

3. Aplique migrações:
   - `python manage.py makemigrations`
   - `python manage.py migrate`

4. Crie superusuário para o admin:
   - `python manage.py createsuperuser`

5. Rode o servidor:
   - `python manage.py runserver`

6. Abra o navegador em:
   - `http://127.0.0.1:8000/admin`

## Como rodar com Docker

1. Monte a imagem (na raiz do projeto):
   - `docker build -t wsbackend-fabrica26 .`

2. Rode o container:
   - `docker run -d -p 8000:8000 wsbackend-fabrica26`

3. Acesse em:
   - `http://localhost:8000`

> Se precisar fazer migrações no container, use `docker exec` para rodar `python manage.py migrate`.

## Como funciona

- `Carro` guarda dados do veículo.
- `Comprador` guarda dados da pessoa, incluindo o carro dela.
- Um carro só pode ter um comprador (e vice-versa) com `OneToOneField`.
- No admin Django é possível criar/editar/excluir carros e compradores.

## Observações

- Se quiser testar, crie um carro no admin e depois um comprador ligado a esse carro.
- O e-mail de comprador é único (`unique=True`).
