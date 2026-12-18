# Manual Django — projeto de estudo `academico`

Projeto Django de estudo construído acompanhando o curso **Desenvolvimento Web com Python e Framework Django** (MOOC do IF Goiano), com as adaptações necessárias para rodar no ambiente atual: **VS Code** em vez de PyCharm, **Django 5.2 LTS** em ambiente virtual próprio e **SQLite** nesta etapa.

A ideia do repositório é guardar, junto do código, o caminho percorrido: cada módulo do curso vira código funcionando aqui — rota, template, model, Admin e formulário — para servir de referência consultável nos próximos projetos (inclusive na ponte com o SUAP, que também é Django).

![Formulário de matrícula em /edu/, servido pelo Django](formulario.png)

## O que já funciona

- **Rota `/edu/`** — página de matrícula servida pela view `view_mensagem`, com template e CSS próprios (`edu/templates/edu/` e `edu/static/edu/`).
- **Model `Matricula`** — campos `nome`, `curso` e `data`, com a migration inicial (`edu/migrations/0001_initial.py`) já criada.
- **Django Admin** — `Matricula` registrada com listagem por nome, curso e data, busca por nome/curso e filtro por curso.
- **Formulário (`MatriculaForm`)** — `ModelForm` com POST, proteção CSRF e `form.save()` funcionando de ponta a ponta: enviou, salvou, redirecionou de volta para `/edu/`.
- **`index.html` na raiz** — protótipo estático da página de matrícula do IFG (nome, curso e e-mail), usado como referência visual da interface.

## Estrutura do projeto

```text
Manual-Django/
|-- academico/          # configurações do projeto (settings, urls, wsgi/asgi)
|   `-- urls.py         # rotas: /admin/ e /edu/
|-- edu/                # aplicativo principal
|   |-- models.py       # model Matricula (nome, curso, data)
|   |-- views.py        # view_mensagem: exibe e processa o formulário
|   |-- forms.py        # MatriculaForm (ModelForm)
|   |-- admin.py        # registro da Matricula no Admin
|   |-- migrations/     # 0001_initial.py
|   |-- templates/edu/  # template da página de matrícula
|   `-- static/edu/     # CSS da página
|-- index.html          # protótipo estático da página de matrícula do IFG
|-- manage.py
`-- .gitignore
```

## Como executar

Pré-requisitos: Python 3.12 e Git. No terminal, dentro da pasta do projeto:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Depois abra:

- `http://127.0.0.1:8000/edu/` — formulário de matrícula;
- `http://127.0.0.1:8000/admin/` — Admin do Django (login do superusuário criado acima).

> No Windows, se o PowerShell bloquear a ativação do ambiente virtual, rode uma única vez: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e tente ativar de novo.

## Adaptações em relação ao curso

| No curso | Neste projeto | Por quê |
|---|---|---|
| PyCharm | VS Code (terminal integrado) | Ambiente de trabalho atual |
| Django 3.2.7 | Django 5.2 LTS | A versão do curso não roda no Python 3.12 (`ModuleNotFoundError: distutils`) |
| PostgreSQL desde o início | SQLite nesta etapa | Avançar nos módulos sem travar na instalação do banco; a troca para PostgreSQL entra quando o curso pedir |

## Status

Em andamento, acompanhando os módulos do curso: rota, template/estáticos, model + migration, Admin e formulário concluídos na prática. Os próximos passos seguem a trilha do curso (consultas, views genéricas, autenticação, API REST, testes e produção).

## Autor

**Luis Renato Silva Fernandes** — estudante de Engenharia de Software (UNIFAN), estagiário de software na Câmara Municipal de Goiânia (GSOF/DTIN).

Projeto de estudo; não é um sistema oficial do IFG.
