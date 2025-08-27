# 🚀 Guia Completo de Deploy na Vercel

## Pré-requisitos
- Conta na [Vercel](https://vercel.com)
- Conta no [GitHub](https://github.com)
- Banco PostgreSQL (para produção)

## Passo a Passo para Deploy

### 1. Preparar o Repositório
```bash
# Inicializar git
git init

# Adicionar todos os arquivos
git add .

# Fazer commit inicial
git commit -m "Initial commit: FastAPI API for Vercel"

# Criar repositório no GitHub e adicionar remote
git remote add origin https://github.com/seu-usuario/nome-do-repositorio.git
git branch -M main
git push -u origin main
```

### 2. Configurar Banco de Dados PostgreSQL

#### Opção 1: Vercel Postgres (Recomendado)
1. Acesse seu dashboard da Vercel
2. Vá em "Storage" → "Create Database"
3. Escolha "PostgreSQL"
4. Siga as instruções para criar o banco
5. Anote a string de conexão

#### Opção 2: Serviços Externos
- **Supabase**: https://supabase.com (free tier)
- **Railway**: https://railway.app (free tier)  
- **ElephantSQL**: https://elephantsql.com (free tier)

### 3. Fazer Deploy na Vercel

#### Método 1: Via GitHub (Recomendado)
1. Acesse [vercel.com](https://vercel.com)
2. Faça login com sua conta GitHub
3. Clique em "New Project"
4. Importe o repositório do GitHub
5. Configure as variáveis de ambiente (veja abaixo)
6. Clique em "Deploy"

#### Método 2: Via Vercel CLI
```bash
# Instalar Vercel CLI
npm i -g vercel

# Fazer deploy
vercel
```

### 4. Configurar Variáveis de Ambiente

No painel da Vercel (Settings → Environment Variables):

| Variável | Valor | Descrição |
|----------|-------|-----------|
| `DATABASE_URL` | `postgresql://user:pass@host:port/db` | URL do PostgreSQL |
| `SECRET_KEY` | `sua-chave-super-secreta-aqui` | Chave para JWT |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `30` | Tempo de expiração do token |

**💡 Dica**: Gere uma chave segura para SECRET_KEY:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 5. Verificar o Deploy

Após o deploy, acesse:
- **URL da API**: https://seu-projeto.vercel.app
- **Documentação**: https://seu-projeto.vercel.app/docs
- **Health Check**: https://seu-projeto.vercel.app/

### 6. Testar a API em Produção

Use o script de teste modificado para a URL de produção:

```python
# Alterar no test_api.py
BASE_URL = "https://seu-projeto.vercel.app"
```

Ou teste via curl:
```bash
# Testar health check
curl https://seu-projeto.vercel.app/

# Testar cadastro
curl -X POST "https://seu-projeto.vercel.app/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "password123"}'
```

## 🔧 Troubleshooting Comum

### Erro: "No module named 'databases'"
- Verifique se todas as dependências estão no `requirements.txt`
- A Vercel instala automaticamente baseado neste arquivo

### Erro de Conexão com Banco
- Verifique se a `DATABASE_URL` está correta
- Confirme se o banco aceita conexões externas
- Teste a conexão localmente primeiro

### Erro 404 nas Rotas
- Verifique o `vercel.json` está configurado corretamente
- As rotas devem apontar para `app.py`

### Token JWT Não Funciona
- Confirme que a `SECRET_KEY` está configurada
- Verifique se é a mesma em desenvolvimento e produção

## 📊 Monitoramento

Após o deploy, monitore:
- **Logs**: No painel da Vercel em "Functions"
- **Performance**: Métricas em "Analytics"
- **Erros**: Console de erros em "Monitoring"

## 🔄 Deploy Contínuo

Para configurar CI/CD:
1. Conecte o repositório GitHub
2. A Vercel fará deploy automático a cada push
3. Configure preview deployments para branches de desenvolvimento

## 🚀 Próximos Passos

1. **Configurar Domínio Customizado**
   - Vá em "Domains" no painel da Vercel
   - Configure seu domínio personalizado

2. **Adicionar SSL**
   - SSL é automático na Vercel
   - Certificados são gerados automaticamente

3. **Otimizar Performance**
   - Configure caching apropriado
   - Use CDN da Vercel para assets estáticos

4. **Monitorar Usage**
   - Acompanje o uso de functions e storage
   - Configure alertas se necessário

## 📞 Suporte

- [Documentação Vercel](https://vercel.com/docs)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [Community Discord](https://vercel.com/discord)

## 🎉 Parabéns!

Sua API FastAPI está no ar! Agora você pode:
- Integrar com frontends
- Desenvolver aplicações móveis
- Criar integrações com outros serviços
- Escalar conforme necessário
