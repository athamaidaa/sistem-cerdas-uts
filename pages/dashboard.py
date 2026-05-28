import streamlit as st
import pandas as pd
import plotly.express as px
from database import engine

if 'login' not in st.session_state or not st.session_state.login:
    st.error("Silakan login terlebih dahulu!")
    st.stop()

st.title("📊 Dashboard Utama & Informasi Kas")
st.markdown("Pantau ringkasan saldo, pemasukan, dan struktur pengeluaran bulanan Anda.")
st.markdown("---")

df = pd.read_sql("SELECT * FROM keuangan", engine)

if df.empty:
    st.info("💡 Belum ada data keuangan terdaftar. Mulai isi transaksi lewat menu **Tambah Data**!")
else:
    df['pemasukan'] = pd.to_numeric(df['pemasukan'], errors='coerce').fillna(0)
    df['pengeluaran'] = pd.to_numeric(df['pengeluaran'], errors='coerce').fillna(0)

    total_masuk = df['pemasukan'].sum()
    total_keluar = df['pengeluaran'].sum()
    saldo = total_masuk - total_keluar

    st.markdown("""
        <style>
            .card {padding: 20px; border-radius: 10px; color: white; text-align: center; font-weight: bold; box-shadow: 2px 2px 10px rgba(0,0,0,0.1);}
            .card-in {background: linear-gradient(135deg, #10B981, #059669);}
            .card-out {background: linear-gradient(135deg, #EF4444, #DC2626);}
            .card-balance {background: linear-gradient(135deg, #3B82F6, #2563EB);}
            .card-title {font-size: 0.9rem; text-transform: uppercase; opacity: 0.9;}
            .card-value {font-size: 1.6rem; margin-top: 5px;}
        </style>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="card card-in"><div class="card-title">💰 Total Pemasukan</div><div class="card-value">Rp {total_masuk:,.0f}</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="card card-out"><div class="card-title">📉 Total Pengeluaran</div><div class="card-value">Rp {total_keluar:,.0f}</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="card card-balance"><div class="card-title">🏛️ Sisa Saldo Kas</div><div class="card-value">Rp {saldo:,.0f}</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    df_kat = df.groupby('kategori')['pengeluaran'].sum().reset_index()
    if df_kat['pengeluaran'].sum() > 0:
        fig = px.pie(df_kat, values='pengeluaran', names='kategori', 
                     hole=0.5, 
                     color_discrete_sequence=px.colors.qualitative.Pastel,
                     title="🍩 Persentase Alokasi Pengeluaran Anda")
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("⚠️ Belum ada transaksi keluar (pengeluaran) untuk dianalisis dalam bentuk grafik.")