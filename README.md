# API FastAPI para Vercel

Uma API completa desenvolvida em Python com FastAPI para gerenciamento de usuários e produtos, preparada para deploy na Vercel.

## 📋 Funcionalidades

- ✅ Cadastro de usuários (POST /auth/register)
- ✅ Login com JWT (POST /auth/login)
- ✅ Listar produtos (GET /products)
- ✅ Criar produto (POST /products) - Autenticado
- ✅ Atualizar produto (PUT /products/:id) - Autenticado
- ✅ Deletar produto (DELETE /products/:id) - Autenticado
- ✅ Banco SQLite (desenvolvimento) e PostgreSQL (produção)
- ✅ Autenticação JWT
- ✅ Validações e tratamento de erros
- ✅ CORS configurado

## 🚀 Como executar localmente

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar variáveis de ambiente
Crie um arquivo `.env` baseado no `.env.example`:
```bash
cp .env.example .env
```

### 3. Executar a aplicação
```bash
uvicorn app:app --reload
```

A API estará disponível em: http://localhost:8000

### 4. Testar a API
Acesse a documentação interativa em: http://localhost:8000/docs

## 📊 Exemplos de uso

### Cadastrar usuário
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"email": "usuario@exemplo.com", "password": "senha123"}'
```

### Fazer login
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "usuario@exemplo.com", "password": "senha123"}'
```

### Criar produto (com autenticação)
```bash
curl -X POST "http://localhost:8000/products" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer SEU_TOKEN_JWT" \
  -d '{"name": "Produto Teste", "price": 99.90, "description": "Descrição do produto"}'
```

## 🚀 Deploy na Vercel

### 1. Preparar o repositório
```bash
git init
git add .
git commit -m "Initial commit"
```

### 2. Conectar com Vercel
- Acesse [vercel.com](https://vercel.com)
- Faça login com sua conta GitHub
- Clique em "New Project"
- Importe seu repositório
- Configure as variáveis de ambiente no painel da Vercel:
  - `DATABASE_URL`: URL do PostgreSQL (ex: postgresql://user:pass@host:port/db)
  - `SECRET_KEY`: Chave secreta para JWT
  - `ACCESS_TOKEN_EXPIRE_MINUTES`: 30

### 3. Variáveis de ambiente necessárias
No painel da Vercel (Settings → Environment Variables):
- `DATABASE_URL`: URL de conexão com PostgreSQL
- `SECRET_KEY`: Chave secreta para JWT (ex: uma string longa e aleatória)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: 30

### 4. Configuração do PostgreSQL
Para produção, você precisa configurar um banco PostgreSQL. Opções:
- **Vercel Postgres**: Integração nativa com Vercel
- **Supabase**: Serviço gratuito
- **Railway**: Outra opção com free tier
- **ElephantSQL**: Serviço gratuito de PostgreSQL

### 5. Comandos de build
A Vercel detectará automaticamente que é uma aplicação Python e usará as configurações dos arquivos:
- `vercel.json`: Configuração das rotas
- `runtime.txt`: Versão do Python
- `requirements.txt`: Dependências

## 🗄️ Estrutura do banco de dados

### Tabela `users`
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Tabela `products`
```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    description TEXT,
    user_id INTEGER NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
);
```

## 🔒 Segurança

- Senhas são criptografadas usando bcrypt
- Autenticação via JWT tokens
- Validação de dados com Pydantic
- CORS configurado para todas as origens (ajuste conforme necessidade)

## 🧪 Testes

Para testar a API localmente, você pode usar:
- Interface Swagger em `/docs`
- Ferramentas como Postman ou Insomnia
- Comandos curl (exemplos no README)

## 📝 Próximos passos após o deploy

1. **Testar a API em produção**: Acesse a URL fornecida pela Vercel + `/docs`
2. **Configurar domínio customizado** (opcional)
3. **Monitorar logs** pelo painel da Vercel
4. **Configurar CI/CD** para deploy automático
5. **Implementar mais funcionalidades** conforme necessidade

## 🆘 Troubleshooting

### Erro de conexão com banco
- Verifique se a URL do PostgreSQL está correta
- Confirme se o banco está aceitando conexões externas

### Erro de dependências
- Execute `pip install -r requirements.txt` novamente
- Verifique se todas as dependências estão no requirements.txt

### Problemas com JWT
- Certifique-se que a `SECRET_KEY` está configurada
- Verifique se o token está sendo enviado no header Authorization

## 📞 Suporte

Para issues e dúvidas, consulte a documentação do:
- [FastAPI](https://fastapi.tiangolo.com/)
- [Vercel Python](https://vercel.com/docs/concepts/functions/serverless-functions/python)
- [SQLAlchemy](https://www.sqlalchemy.org/)
