import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import os

# --- KİŞİSELLEŞTİRME FIRSATI ---
# Başlığı ve ikonları değiştirebilirsiniz!
st.set_page_config(page_title="Süper Mim", page_icon="🚀")

st.title("🚀 Benim Mim Atölyem")

st.sidebar.header("📂 Resim Seçimi")

# ÖNEMLİ: Bu kod M6L4/2 klasöründen çalışacağı için
# 'M6L3/templates' yerine sadece 'templates' diyoruz.
# Çünkü bu klasör app.py'nin yanında olacak.
try:
    dosyalar = os.listdir("templates")
except:
    dosyalar = []
    
yuklenen_dosya = st.sidebar.file_uploader("Bilgisayardan Yükle", type=["jpg", "png", "jpeg"])
secilen_sablon = st.sidebar.selectbox("Veya Şablondan Seç", dosyalar)
resim_yolu = f"templates/{secilen_sablon}"

# --- RESİM AÇMA ---
if yuklenen_dosya is not None:
    orijinal_resim = Image.open(yuklenen_dosya)
else:
    try:
        orijinal_resim = Image.open(resim_yolu)
    except:
        st.error("Resim yüklenemedi! Lütfen 'templates' klasörünü kontrol edin.")
        st.stop()

resim = orijinal_resim.copy()
boyut = int(resim.width / 15)

# --- FİLTRE VE ÇİZİM ---
if st.sidebar.button("Siyah-Beyaz Filtre"):
    resim = resim.convert("L")

draw = ImageDraw.Draw(resim)
# Font dosyasını da yanından alıyor
try:
    font = ImageFont.truetype("font.ttf", boyut)
except:
    font = ImageFont.load_default()

st.sidebar.header("📝 Yazı Ayarları")
ust_yazi = st.sidebar.text_input("Üst Yazı", "Ders Bitti")
alt_yazi = st.sidebar.text_input("Alt Yazı", "Projeyi Yayınla")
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
