# 📨 Automação de Envio de Procurações para Instituições Financeiras

Automação do processo de envio de e-mails de procuração para instituições financeiras, desenvolvido para uma assessoria de negociação de dívidas fictícia (**Vértice Assessoria** — projeto de portfólio).

> ⚠️ **Aviso:** Este projeto foi desenvolvido com base em uma demanda real do ambiente de trabalho e adaptado para fins de portfólio. Todos os dados, nomes, e-mails e credenciais são fictícios.

---

## 🧩 Problema

Uma assessoria de negociação precisava enviar e-mails formais de procuração para diversas instituições financeiras, solicitando informações sobre os contratos de seus clientes — como valor de quitação, parcelas em atraso e existência de processos de busca e apreensão.

O processo era feito **manualmente**, e-mail por e-mail, o que consumia horas da equipe operacional e gerava risco de erros e inconsistências no texto enviado.

---

## 💡 Solução

Script Python que lê uma planilha Excel com os dados dos clientes e automatiza todo o fluxo:

1. Lê os dados dos clientes na planilha (`Nome`, `CPF`, `Banco`, `Serviço`)
2. Identifica o e-mail correto da instituição financeira via dicionário mapeado
3. Gera o corpo do e-mail de forma personalizada por cliente
4. Aplica regra adicional para contratos de veículo (pergunta sobre busca e apreensão)
5. Realiza o envio via SMTP com intervalo de segurança entre os disparos
6. Registra o resultado de cada envio em um log Excel

---

## 📊 Impacto

| Antes | Depois |
|-------|--------|
| Envio manual e-mail por e-mail | Envio automático para toda a base |
| Alto risco de erro no texto | Padronização total das mensagens |
| Sem rastreabilidade dos envios | Log Excel gerado automaticamente |
| Horas de trabalho operacional | Execução completa em minutos |

---

## 🗂️ Estrutura do Projeto

```
📁 automacao-procuracoes/
├── 📄 enviar_procuracoes.py        # Script principal
├── 📄 clientes_procuracoes.xlsx    # Planilha de entrada (não incluída — dados fictícios)
├── 📄 log_envio_procuracoes.xlsx   # Log de envios gerado automaticamente
├── 📄 .env.example                 # Modelo de configuração de credenciais
├── 📄 .gitignore                   # Arquivos ignorados pelo Git
└── 📄 README.md
```

---

## 🛠️ Tecnologias

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SMTP](https://img.shields.io/badge/SMTP-Email-DD4B39?style=for-the-badge&logo=gmail&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)

---

## ⚙️ Como executar

### 1. Clone o repositório
```bash
git clone https://github.com/renannscamara/automacao-procuracoes.git
cd automacao-procuracoes
```

### 2. Instale as dependências
```bash
pip install pandas openpyxl python-dotenv
```

### 3. Configure as credenciais
Renomeie `.env.example` para `.env` e preencha:
```
EMAIL_ORIGEM=seuemail@gmail.com
SENHA_APP=sua_senha_de_app_gmail
```
> Para criar uma senha de app no Gmail: [Acesse aqui](https://myaccount.google.com/apppasswords)

### 4. Prepare a planilha
Crie um arquivo `clientes_procuracoes.xlsx` com as colunas:

| Nome | CPF | Banco | Serviço |
|------|-----|-------|---------|

> O campo `Serviço` aceita valores como `veiculo`, `cartao`, `emprestimo`, etc.  
> Quando o serviço for `veiculo`, o e-mail inclui automaticamente a pergunta sobre busca e apreensão.

### 5. Execute
```bash
python enviar_procuracoes.py
```

---

## 📋 Regras de negócio aplicadas

- O destinatário é definido automaticamente com base no banco informado na planilha
- Se o banco não estiver mapeado no dicionário, o cliente é registrado no log como `BANCO NÃO ENCONTRADO` e o envio é pulado
- Contratos do tipo `veiculo` recebem uma pergunta adicional sobre processo de busca e apreensão
- Um intervalo de 5 segundos é aplicado entre cada envio para evitar bloqueios pelo servidor SMTP

---

## 🔗 Projeto relacionado

Este projeto faz parte de uma série de automações administrativas desenvolvidas para o mesmo contexto:  
👉 [Pipeline de Feedback Semanal Automatizado](https://github.com/renannscamara/pipeline-feedback-semanal)

---

## 👤 Autor

**Renan Câmara** — [LinkedIn](https://linkedin.com/in/renannicacio) · [GitHub](https://github.com/renannscamara)
