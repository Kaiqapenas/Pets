# Pets — Galeria de Adoção (Digitown)

Back-end Django com API REST e galeria pública de pets para adoção.

## Pré-requisitos

- Python 3.11+ recomendado
- pip

## Setup local

```bash
# 1. Clone o repositório
git clone https://github.com/Kaiqapenas/Pets.git
cd Pets

# 2. Crie e ative o ambiente virtual
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Linux / macOS
# source .venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure as variáveis de ambiente
copy .env.example .env
# (Linux/macOS: cp .env.example .env)
# Edite o .env e defina um SECRET_KEY próprio

# 5. Aplique as migrations
python manage.py migrate

# 6. Crie um usuário admin (necessário para o painel e upload de imagens)
python manage.py createsuperuser

# 7. Suba o servidor
python manage.py runserver
```

Acesse:

- Galeria: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- API: http://127.0.0.1:8000/api/

## API

| Método | Endpoint | Acesso | Descrição |
|--------|----------|--------|-----------|
| `GET` | `/api/pets/` | Público | Lista pets (filtros: `especie`, `porte`, `status`) |
| `GET` | `/api/pets/<id>/` | Público | Detalhe do pet com galeria |
| `POST` | `/api/pets/<id>/galeria/` | Staff | Upload de imagens (`imagens` multipart) |
| `POST` | `/api/adocoes/` | Autenticado | Criar solicitação de adoção |

### Exemplos

```bash
# Listar pets disponíveis
curl http://127.0.0.1:8000/api/pets/

# Filtrar por espécie e porte
curl "http://127.0.0.1:8000/api/pets/?especie=CAO&porte=M"

# Upload de imagens (usuário staff, sessão autenticada)
curl -X POST http://127.0.0.1:8000/api/pets/1/galeria/ \
  -F "imagens=@foto1.jpg" \
  -F "imagens=@foto2.jpg" \
  --cookie "sessionid=..."
```

## Estrutura

```
config/          # Projeto Django (settings, urls)
pets/            # App: models, admin, API, galeria
static/          # CSS do admin
requirements.txt
.env.example     # Modelo de variáveis de ambiente
```

## Notas

- O arquivo `.env` não é versionado — cada pessoa cria o seu a partir do `.env.example`.
- Imagens enviadas ficam em `media/` (também ignorado pelo Git).
- Em produção: `DEBUG=False`, `SECRET_KEY` forte e `ALLOWED_HOSTS` adequados.
