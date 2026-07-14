import streamlit as st
import requests
import xml.etree.ElementTree as ET
from datetime import datetime

# Judul dan Layout
st.set_page_config(page_title="Forex Tracker", layout="centered")
st.title("📈 Forex News Tracker")

# Fungsi Data
def get_data():
    url = "https://nfs.faireconomy.media/ff_calendar_thisweek.xml"
    try:
        response = requests.get(url)
        root = ET.fromstring(response.content)
        today = datetime.now().strftime("%m-%d-%Y")
        data = []
        for event in root.findall('event'):
            if event.find('date').text == today and event.find('impact').text.strip() == "High":
                data.append({"Jam": event.find('time').text, "Currency": event.find('country').text, "Berita": event.find('title').text})
        return data
    except: return []

# Tampilan
if st.button("Refresh Data"):
    st.rerun()

news = get_data()
st.table(news) if news else st.write("Tidak ada berita High Impact hari ini.")

# Kalkulator Entry
st.subheader("Calculator Entry")
price = st.number_input("Harga Market:", format="%.5f")
buffer = st.number_input("Jarak Pips:", value=20)

if st.button("Hitung"):
    b = buffer * 0.0001
    st.success(f"BUY: {round(price+b, 5)} | SL: {round(price, 5)} | TP: {round(price+(b*2), 5)}")
    st.error(f"SELL: {round(price-b, 5)} | SL: {round(price, 5)} | TP: {round(price-(b*2), 5)}")