import pandas as pd
import smtplib
from email.message import EmailMessage
from datetime import datetime
from dotenv import load_dotenv
import os
import time

# === CONFIGURAÇÕES ===
load_dotenv()

EMAIL_REMETENTE = os.getenv("EMAIL_ORIGEM")
SENHA_EMAIL = os.getenv("SENHA_APP")
SERVIDOR_SMTP = "smtp.gmail.com"
PORTA_SMTP = 587

# === MAPA DE E-MAILS POR INSTITUIÇÃO FINANCEIRA ===
# Nota: e-mails abaixo são fictícios e utilizados apenas para fins de demonstração
EMAILS_BANCOS = {
    "Banco Alpha":      "negociacao@bancoalpha.com.br",
    "Banco Beta":       "acordo@bancobeta.com.br",
    "Banco Gama":       "atendimento@bancogama.com.br",
    "Banco Delta":      "cobranca@bancodelta.com.br",
    "Financeira Épsilon": "contato@financeira-epsilon.com.br",
    "Financeira Zeta":  "juridico@financeira-zeta.com.br",
    "Banco Eta":        "ouvidoria@bancoeta.com.br",
    "Banco Theta":      "negociar@bancotheta.com.br",
    "Financeira Iota":  "acordo@financeira-iota.com.br",
    "Banco Kappa":      "atendimento@banckappa.com.br",
}

# === LÊ A PLANILHA COM OS DADOS DOS CLIENTES ===
df = pd.read_excel("clientes_procuracoes.xlsx")

# === LOOP DE ENVIO ===
log_envios = []

for index, row in df.iterrows():
    nome = row["Nome"]
    cpf = row["CPF"]
    banco = row["Banco"]
    servico = str(row["Serviço"]).strip().lower()

    destinatario = EMAILS_BANCOS.get(banco)
    if not destinatario:
        print(f"[ERRO] Banco não encontrado: {banco} (cliente: {nome})")
        log_envios.append((nome, banco, "", datetime.now(), "BANCO NÃO ENCONTRADO"))
        continue

    # === CORPO DO E-MAIL ===
    corpo = f"""Prezados,

Na qualidade de procurador do(a) Sr.(a) {nome}, inscrito(a) no CPF sob o nº {cpf}, \
que possui um contrato de financiamento de {servico}, e diante da dificuldade financeira \
que vem impossibilitando honrar o débito, com a finalidade de formular uma proposta de \
composição amigável do contrato celebrado com esta Instituição Financeira, requeremos \
o que se segue:

a) Qual o valor para quitação total deste contrato?
b) Quantas parcelas encontram-se em atraso?
c) Qual o valor total da dívida atual?
"""
    if servico == "veiculo":
        corpo += "d) Este veículo possui processo de busca e apreensão?\n"

    corpo += "\n\nAtenciosamente,\n\nVértice Assessoria Ltda."

    # === MONTA E ENVIA A MENSAGEM ===
    msg = EmailMessage()
    msg["Subject"] = f"NEGOCIAÇÕES REFERENTES AO(A) CLIENTE: {nome}"
    msg["From"] = EMAIL_REMETENTE
    msg["To"] = destinatario
    msg.set_content(corpo)

    try:
        with smtplib.SMTP(SERVIDOR_SMTP, PORTA_SMTP) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_REMETENTE, SENHA_EMAIL)
            smtp.send_message(msg)
        print(f"[✓] E-mail enviado para {destinatario} (cliente: {nome})")
        log_envios.append((nome, banco, destinatario, datetime.now(), "ENVIADO"))
    except Exception as e:
        print(f"[X] Falha no envio para {destinatario}: {e}")
        log_envios.append((nome, banco, destinatario, datetime.now(), f"ERRO: {e}"))

    time.sleep(5)

# === SALVA LOG ===
log_df = pd.DataFrame(log_envios, columns=["Nome", "Banco", "E-mail", "Data/Hora", "Status"])
log_df.to_excel("log_envio_procuracoes.xlsx", index=False)

print("\n✅ Processo finalizado. Log salvo em log_envio_procuracoes.xlsx")
