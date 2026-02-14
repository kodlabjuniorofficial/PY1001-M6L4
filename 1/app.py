import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import os

st.title("🎨 Filtre Ustası (Ödev)")

st.sidebar.header("📂 Resim Kaynağı")

try:
    dosyalar = os.listdir("M6L3/templates") # Dosya yoluna dikkat, M6L4'te de aynısı
except:
    dosyalar = []

yuklenen_dosya = st.sidebar.file_uploader("Bilgisayardan Yükle", type=["jpg", "png", "jpeg"])
secilen_sablon = st.sidebar.selectbox("Veya Şablondan Seç", dosyalar)
resim_yolu = f"M6L3/templates/{secilen_sablon}"

if yuklenen_dosya is not None:
    orijinal_resim = Image.open(yuklenen_dosya)
else:
    try:
        orijinal_resim = Image.open(resim_yolu)
    except:
        st.error("Resim yüklenemedi! Şablon klasörünü kontrol edin.")
        st.stop()

resim = orijinal_resim.copy()
boyut = int(resim.width / 15)

if st.sidebar.button("Siyah-Beyaz Filtre Uygula"):
    resim = resim.convert("L")

draw = ImageDraw.Draw(resim)
font = ImageFont.truetype("M6L3/font.ttf", boyut)

st.sidebar.header("📝 Metin Ayarları")
ust_yazi = st.sidebar.text_input("Üst Yazı", "Ders Başladı")
alt_yazi = st.sidebar.text_input("Alt Yazı", "Kod Yazıyorum")
ust_renk = st.sidebar.color_picker("Üst Renk", "#FFFFFF")
alt_renk = st.sidebar.color_picker("Alt Renk", "#FFFF00") 

if ust_yazi:
    try:
        draw.text((resim.width / 2, boyut), ust_yazi, font=font, fill=ust_renk, anchor="mm")
    except:
        draw.text((resim.width / 2, boyut), ust_yazi, font=font, fill="white", anchor="mm")

if alt_yazi:
    try:
        draw.text((resim.width / 2, resim.height - boyut), alt_yazi, font=font, fill=alt_renk, anchor="mm")
    except:
        draw.text((resim.width / 2, resim.height - boyut), alt_yazi, font=font, fill="white", anchor="mm")

st.image(resim)
