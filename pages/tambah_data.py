import streamlit as st
import pandas as pd
from database import engine

if 'login' not in st.session_state or not st.session_state.login:
    st.error("Silakan login terlebih dahulu!")
    st.stop()

st.title("✏️ Pencatatan Transaksi Baru")
st.markdown("Masukkan data transaksi kas masuk atau keluar Anda ke dalam sistem.")
st.markdown("---")

with st.container(border=True):
    st.subheader("📝 Formulir Transaksi")
    
    bulan = st.selectbox("📅 Pilih Transaksi Bulan", ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"])
    jenis = st.radio("🔄 Jenis Transaksi Kas", ["Pemasukan", "Pengeluaran"], horizontal=True)
    
    col_nominal, col_kat = st.columns(2)
    with col_nominal:
        nominal = st.number_input("💵 Jumlah Nominal (Rp)", min_value=0, step=10000, format="%d")
    with col_kat:
        kategori = st.selectbox("🏷️ Pilihan Kategori", ["Gaji", "Makanan", "Transportasi", "Gaya Hidup", "Tagihan", "Lain-lain"])
    
    st.markdown("<br>", unsafe_allow_html=True)
    tombol_simpan = st.button("Simpan Catatan Transaksi 💾", use_container_width=True, type="primary")

if tombol_simpan:
    if nominal <= 0:
        st.error("❌ Transaksi gagal disimpan! Angka nominal wajib lebih dari Rp 0.")
    else:
        pemasukan_val = nominal if jenis == "Pemasukan" else 0
        pengeluaran_val = nominal if jenis == "Pengeluaran" else 0
        
        data_baru = pd.DataFrame({
            'bulan': [bulan],
            'pemasukan': [pemasukan_val],
            'pengeluaran': [pengeluaran_val],
            'kategori': [kategori]
        })
        
        data_baru.to_sql('keuangan', engine, if_exists='append', index=False)
        st.toast(f"Sukses mencatat data {jenis} baru!", icon="🚀")
        st.success(f"✅ Data transaksi sebesar Rp {nominal:,.0f} sukses dimasukkan ke database!")