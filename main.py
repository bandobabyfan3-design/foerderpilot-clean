import streamlit as st
import smtplib
import ssl
from email.mime.text import MIMEText

st.set_page_config(page_title="FörderPilot AI", page_icon="🚀")

EMAIL = "bandobabyfan3@gmail.com"
PASSWORD = "wfph ehnf mkxf quro"

def send_email(to, name, bundesland):

    subject = "Förderanalyse gestartet"

    body = f"""
Hallo {name},

Ihre Förderanalyse für {bundesland} wurde gestartet.

Wir melden uns zeitnah mit Details.

FörderPilot AI
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = to

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(EMAIL, PASSWORD)
        server.sendmail(EMAIL, to, msg.as_string())


st.title("🚀 FörderPilot AI")
st.write("Kostenlose Fördermittel Analyse")

name = st.text_input("Name")
email = st.text_input("Email")

bundesland = st.selectbox(
    "Bundesland",
    [
        "Baden-Württemberg",
        "Bayern",
        "Berlin",
        "Brandenburg",
        "Bremen",
        "Hamburg",
        "Hessen",
        "Mecklenburg-Vorpommern",
        "Niedersachsen",
        "Nordrhein-Westfalen",
        "Rheinland-Pfalz",
        "Saarland",
        "Sachsen",
        "Sachsen-Anhalt",
        "Schleswig-Holstein",
        "Thüringen"
    ]
)

if st.button("Analyse starten"):

    if name and email:
        send_email(email, name, bundesland)
        st.success("Analyse gestartet. Email wurde gesendet.")
    else:
        st.error("Bitte alle Felder ausfüllen.")
