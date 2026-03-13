import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dashboard Data", layout="wide")

st.title("📋 Dashboard Data Pekerja")

# membaca data excel
data = pd.read_excel("_Data Base Pekerja Potensi & sudah dinyatakan PAK.xlsx")

# SEARCH DATA
st.subheader("🔍 Cari Data")
search = st.text_input("Masukkan kata kunci")

if search:
    data = data[data.astype(str).apply(lambda x: x.str.contains(search, case=False)).any(axis=1)]

st.dataframe(data)

# FORM INPUT DATA
st.subheader("➕ Tambah Data")

with st.form("form_data"):
    inputs = {}

    for col in data.columns:
        inputs[col] = st.text_input(f"Masukkan {col}")

    submit = st.form_submit_button("Tambah Data")

    if submit:
        data_baru = pd.DataFrame([inputs])
        data = pd.concat([data, data_baru], ignore_index=True)
        data.to_excel("Data Base Pekerja Potensi & sudah dinyatakan PAK.xlsx", index=False)
        st.success("Data berhasil ditambahkan!")