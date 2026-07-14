import streamlit as st
import pandas as pd
import requests
import xml.etree.ElementTree as ET
from datetime import datetime

# --- SETTING HALAMAN ---
st.set_page_config(page_title="Forex Tracker", layout="centered")
st.title("📈 Forex News Tracker")

# --- FUNGSI DATA ---
def get_news_data():
    url = "https://nfs.faireconomy.media/ff_calendar_thisweek.xml"
    try:
        response = requests.get(url, timeout=10)
        root = ET.fromstring(response.content)
        today = datetime.now().strftime("%m-%d-%Y")
        news_list = []
        for event in root.findall('event'):
            if event.find('date').text == today and event.find('impact').text.strip() == "High":
                news_list.append({
                    "Jam": event.find('time').text,
                    "Pair": event.find('country').text,
                    "Berita": event.find('title').text
                })
        return news_list
    except:
        return []

# --- TAMPILAN BERITA ---
st.subheader("High Impact News Today")
news = get_news_data()
if news:
    df = pd.DataFrame(news)
    st.dataframe(df, use_container_width=True)
else:
    st.info("Tidak ada berita High Impact hari ini.")

if st.button("Refresh Berita"):
    st.rerun()

st.divider()

# --- KALKULATOR ENTRY ---
st.subheader("Calculator Entry")
col1, col2 = st.columns(2)
with col1:
    price = st.number_input("Harga Market:", format="%.5f", value=1.0000)
with col2:
    buffer_pips = st.number_input("Jarak Pips (Buffer):", value=20)

if st.button("Hitung Entry & TP/SL"):
    b = buffer_pips * 0.0001
    
    # Kalkulasi
    buy_stop = round(price + b, 5)
    buy_tp = round(buy_stop + (b * 2), 5)
    buy_sl = round(buy_stop - b, 5)
    
    sell_stop = round(price - b, 5)
    sell_tp = round(sell_stop - (b * 2), 5)
    sell_sl = round(sell_stop + b, 5)
    
    # Tampilan Hasil
    st.success(f"**BUY STOP**\n\nEntry: {buy_stop} | TP: {buy_tp} | SL: {buy_sl}")
    st.error(f"**SELL STOP**\n\nEntry: {sell_stop} | TP: {sell_tp} | SL: {sell_sl}")