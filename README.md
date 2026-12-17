
# Guia Comercial

Sistema de guia comercial desenvolvido com Python e Django, permitindo cadastrar, organizar, pesquisar e divulgar estabelecimentos comerciais e prestadores de serviços.

## Tecnologias utilizadas

- Python
- Django
- SQLite
- HTML5
- CSS3
- Bootstrap
- Bootstrap Icons

## Funcionalidades

- Listagem de estabelecimentos comerciais.
- Organização por categorias.
- Pesquisa por comércio, categoria ou bairro.
- Página de detalhes dos estabelecimentos.
- Cadastro de novos estabelecimentos.
- Aprovação de cadastros pelo administrador.
- Painel administrativo Django.
- Layout responsivo para dispositivos móveis.

## Requisitos

Antes de começar, você precisa ter instalado:

- Python 3.10 ou superior.
- Git.
- Pip (gerenciador de pacotes Python).

## 1. Baixar o projeto

Clone o repositório:

```bash
git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
```

Entre na pasta:

```bash
cd SEU-REPOSITORIO
```

## 2. Criar o ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente virtual.

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux:**

```bash
source venv/bin/activate
```

## 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

## 4. Criar o banco de dados

Execute as migrações:

```bash
python manage.py migrate
```

## 5. Inserir dados iniciais

Para cadastrar as categorias e os estabelecimentos de demonstração, execute:

```bash
python banco_de_comercios.py
```

Esse comando adicionará 10 categorias e 20 estabelecimentos de demonstração.

## 6. Criar um administrador

Para acessar o painel administrativo:

```bash
python manage.py createsuperuser
```

Informe nome de usuário, e-mail e senha solicitados.

## 7. Executar o projeto

```bash
python manage.py runserver
```

Acesse no navegador:

**Site:**

http://127.0.0.1:8000/

**Painel administrativo:**

http://127.0.0.1:8000/admin/

## Estrutura do projeto

```text
projeto/
│
├── config/
├── comercios/
├── templates/
├── static/
├── dados/
├── manage.py
├── popular_banco.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Observações

- O banco de dados SQLite é criado localmente durante a instalação.
- Os dados de demonstração são inseridos pelo script `popular_banco.py`.
- Os estabelecimentos de demonstração são cadastrados como aprovados.
- O painel administrativo permite gerenciar categorias e estabelecimentos.
- Cada instalação possui seu próprio banco de dados.

## Licença

Projeto desenvolvido para fins de estudo e utilização como guia comercial.

Consulte os termos de licença antes de utilizar, modificar ou redistribuir o projeto.
