# Deploy Rápido para GitHub Pages

## 🚀 Comandos Prontos para Executar

### Passo 1: Inicializar Git (se ainda não tiver)
```powershell
cd "C:\Users\Vinicius Arenales\.gemini\antigravity\scratch\receitas-antiglicemicas"
git init
```

### Passo 2: Adicionar arquivos necessários
```powershell
git add index.html styles.css images/
```

### Passo 3: Fazer commit
```powershell
git commit -m "Adicionar livro de 50 receitas antiglicêmicas"
```

### Passo 4: Criar repositório no GitHub
1. Acesse: https://github.com/new
2. Nome do repositório: `receitas-antiglicemicas`
3. Deixe como "Public"
4. NÃO marque "Initialize with README"
5. Clique em "Create repository"

### Passo 5: Conectar com GitHub e fazer push
**IMPORTANTE: Substitua SEU-USUARIO pelo seu username do GitHub**

```powershell
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/receitas-antiglicemicas.git
git push -u origin main
```

### Passo 6: Ativar GitHub Pages
1. No repositório, vá em **Settings**
2. Menu lateral → **Pages**
3. Em "Source" → Selecione **main** branch
4. Clique em **Save**
5. Aguarde 1-2 minutos

**Seu site estará em:**
```
https://SEU-USUARIO.github.io/receitas-antiglicemicas/
```

---

## 🔄 Para Atualizar o Site Depois

Sempre que modificar as receitas:

```powershell
cd "C:\Users\Vinicius Arenales\.gemini\antigravity\scratch\receitas-antiglicemicas"
git add .
git commit -m "Atualizar receitas"
git push
```

O site atualiza automaticamente em 1-2 minutos!

---

## 🌐 Usar Domínio Próprio (Opcional)

Se você tem um domínio (ex: `minhasreceitas.com`):

1. No GitHub Pages settings, adicione em "Custom domain"
2. No seu provedor de domínio, adicione registro CNAME:
   - **Nome:** `www` ou `@`
   - **Valor:** `SEU-USUARIO.github.io`

---

## ✅ Checklist

- [ ] Criar repositório no GitHub
- [ ] Executar comandos git
- [ ] Ativar GitHub Pages
- [ ] Testar o site online
- [ ] (Opcional) Configurar domínio próprio
