import streamlit as st
import time
import pandas as pd

#Mengimport Alforitma
from tubesaka import menghitung_iteratif, menghitung_rekursif, memoization

# Theme & Header
st.set_page_config(
    page_title="Simulasi Robot Fibonacci",
    page_icon="🤖",
    layout="centered"
)

# Sidebar
st.sidebar.title("🤖 Robot Tangga")
st.sidebar.caption("Analisis Algoritma Fibonacci")

menu = st.sidebar.radio(
    "Navigasi",
    ["🏠 Home", "⚙️ Simulasi", "📊 Analisis", "ℹ️ Tentang"]
)

# Home
if menu == "🏠 Home":
    st.title("🤖 Simulasi Langkah Robot dengan Fibonacci")

    st.markdown("""
    ### 📌 Latar Belakang
    Robot harus menaiki tangga dengan aturan:
    - 1 Langkah
    - 2 Langkah

    Permasalahan ini identik dengan **Deret Fibonacci** dan sangat relevan
    untuk **Analisis Kompleksitas Algoritma (AKA)**.
    """)

    st.success("👉 Gunakan Menu **Simulasi** Untuk Mencoba Algoritma.")

# Simulasi
elif menu == "⚙️ Simulasi":
    st.header("⚙️ Simulasi Perhitungan")

    col1, col2 = st.columns(2)

    with col1:
        n = st.number_input(
            "Jumlah Anak Tangga",
            min_value=1,
            max_value=35,
            value=10
        )

    with col2:
        metode = st.selectbox(
            "Metode Algoritma",
            ["Iteratif", "Rekursif", "Memoization (DP)"]
        )

    if st.button("🚀 Hitung"):
        start = time.time()

        if metode == "Iteratif":
            hasil = menghitung_iteratif(n)
        elif metode == "Rekursif":
            hasil = menghitung_rekursif(n)
        else:
            hasil = memoization(n)

        end = time.time()

        colA, colB = st.columns(2)
        colA.metric("Jumlah Cara", hasil)
        colB.metric("Waktu (Detik)", f"{end-start:.6f}")

# Analisis
elif menu == "📊 Analisis":
    st.header("📊 Analisis Performa Algoritma")

    st.markdown("""
    | Algoritma | Kompleksitas |
    |----------|-------------|
    | Iteratif | O(n) |
    | Rekursif | O(2ⁿ) |
    | Memoization | O(n) |
    """)

    data = {"n": [], "Iteratif": [], "Rekursif": [], "Memoization": []}

    for i in range(1, 35):
        data["n"].append(i)

        start = time.time()
        menghitung_iteratif(i)
        data["Iteratif"].append(time.time() - start)

        start = time.time()
        menghitung_rekursif(i)
        data["Rekursif"].append(time.time() - start)

        start = time.time()
        memoization(i)
        data["Memoization"].append(time.time() - start)

    df = pd.DataFrame(data)
    st.line_chart(df.set_index("n"))

#Tentang
elif menu == "ℹ️ Tentang":
    st.header("ℹ️ Tentang Aplikasi")

    st.write("""
    Aplikasi ini dibuat untuk Tugas Besar mata kuliah
    **Analisis Kompleksitas Algoritma (AKA)**.

    Fokus utama:
    - Perbandingan algoritma Fibonacci
    - Analisis running time T(n)
    - Implementasi antarmuka interaktif
    """)
