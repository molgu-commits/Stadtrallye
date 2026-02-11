import streamlit as st
import pandas as pd
from datetime import datetime
import os

# Konfiguration der Seite
st.set_page_config(page_title="Stadtrallye Luxemburg", page_icon="🇱🇺")

# --- LEHRER MODUS PASSWORT ---
ADMIN_PASSWORD = "lux-lehrer-2026"

# Titel und Einleitung
st.title("🇱🇺 Stadtrallye Luxemburg")
st.write("Willkommen Teams! Beantwortet die Fragen und ladet eure Fotos hoch.")

# Team Name Eingabe
team_name = st.text_input("Wie lautet euer Team-Name?", placeholder="z.B. Die roten Löwen")

if team_name:
    st.divider()
    
    # --- STATION 1 ---
    st.header("Station 1: Gëlle Fra")
    s1_answer = st.radio("In welche Himmelsrichtung blickt sie?", ["Norden", "Osten", "Süden", "Westen"])
    s1_photo = st.file_uploader("Gruppenfoto Gëlle Fra", type=['jpg', 'png', 'jpeg'], key="photo1")

    # --- STATION 2 ---
    st.header("Station 2: Palais")
    s2_count = st.number_input("Wie viele Schritte geht die Wache?", min_value=0, step=1)
    s2_text = st.text_area("Pro/Contra Monarchie (1 Satz):")

    # --- STATION 3 ---
    st.header("Station 3: Corniche")
    s3_photo = st.file_uploader("Kreativ-Foto (Perspektive)", type=['jpg', 'png', 'jpeg'], key="photo3")

    # --- ABSENDEN ---
    if st.button("Ergebnisse absenden 🚀"):
        # Hier würde man normalerweise in eine DB speichern
        # Für dieses Beispiel speichern wir eine Bestätigung
        st.success(f"Bravo Team {team_name}! Eure Antworten wurden gespeichert.")
        st.balloons()

# --- LEHRER AUSWERTUNG (Versteckt) ---
st.sidebar.title("Bereich für Lehrkräfte")
pwd = st.sidebar.text_input("Passwort eingeben", type="password")

if pwd == ADMIN_PASSWORD:
    st.sidebar.success("Login erfolgreich!")
    st.header("📊 Lehrer-Auswertung")
    st.write("Hier würden die Ergebnisse der Teams in einer Tabelle erscheinen.")
    # In einer Vollversion würde man hier ein CSV oder eine Datenbank auslesen