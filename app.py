import streamlit as st
import pandas as pd
import sys
import os

# Menambahkan trik deteksi jalur otomatis untuk lingkungan Streamlit Cloud
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import engine

# Inisialisasi status login di session state sebelum hal lain berjalan
if 'login' not in st.session_state:
    st.session_state.login = False

# =========================================================================
# LOGIKA NAVIGASI (Hanya aktif setelah pengguna berhasil login)
# =========================================================================
if st.session_state.login:
    # 1. Daftarkan semua halaman anak di folder pages/
    dashboard_page = st.Page("pages/dashboard.py", title="Dashboard", icon="📊")
    tambah_data_page = st.Page("pages/tambah_data.py", title="Tambah Data", icon="✏️")
    data_keuangan_page = st.Page("pages/data_keuangan.py", title="Data Keuangan", icon="📋")
    analisis_ai_page = st.Page("pages/analisis_ai.py", title="Analisis Keuangan", icon="🧠")
    profile_page = st.Page("pages/profile.py", title="Profile", icon="👤")

    # 2. Inisialisasi navigasi sesuai urutan
    pg = st.navigation([
        dashboard_page, 
        tambah_data_page, 
        data_keuangan_page, 
        analisis_ai_page, 
        profile_page
    ])
    
    # 3. KUSTOMISASI CSS (Menjamin Garis Rapi dan Selalu di Atas Dashboard)
    st.markdown("""
        <style>
            /* Memberikan ruang di atas menu agar tidak tertutup judul */
            [data-testid="stSidebarNav"] {
                padding-top: 135px !important;
                position: relative;
            }
            
            /* Menyuntikkan Teks Judul dan Sub-judul */
            [data-testid="stSidebarNav"]::before {
                content: "Smart Finance\\A Smart System\\A\\A EXPERT SYSTEM • RULE BASED AI";
                white-space: pre-wrap;
                position: absolute;
                top: 25px;
                left: 20px;
                font-size: 1.6rem;
                font-weight: bold;
                color: #F8FAFC;
                line-height: 1.2;
                font-family: "Source Sans Pro", sans-serif;
            }
            
            /* MEMBUAT GARIS PEMBATAS ASLI TEPAT DI ATAS DASHBOARD */
            div[data-testid="stSidebarNavItems"] {
                margin-top: 20px;
                border-top: 1px solid #334155; /* Garis pembatas solid abu-abu */
                padding-top: 15px; /* Jarak pas antara garis dengan menu Dashboard */
            }
        </style>
    """, unsafe_allow_html=True)
        
    # Jalankan halaman yang terpilih
    pg.run()

    with st.sidebar:
        # Bagian Bawah Sidebar: Kotak Informasi Versi Aplikasi (Footnote)
        st.markdown("""
            <div style="position: fixed; bottom: 20px; left: 20px; width: 260px; background-color: #1E293B; padding: 15px; border-radius: 10px; border: 1px solid #334155;">
                <p style="margin: 0px; color: #94A3B8; font-size: 0.75rem;">v1.0.0 • Sistem Pakar</p>
                <p style="margin: 0px; color: #F8FAFC; font-size: 0.85rem; font-weight: bold;">Diagnosa Kesehatan Keuangan</p>
            </div>
        """, unsafe_allow_html=True)

# =========================================================================
# HALAMAN LOGIN (Muncul jika status login masih False)
# =========================================================================
else:
    st.set_page_config(page_title="Login - Smart Finance AI", page_icon="🧠", layout="centered")
    
    st.markdown("""
        <style>
            [data-testid="stSidebarNav"] {display: none !important;}
            [data-testid="collapsedControl"] {display: none !important;}
            section[data-testid="stSidebar"] {display: none !important;}
            .main-title {text-align: center; font-size: 2.3rem; font-weight: bold; color: #1E3A8A; margin-bottom: 5px;}
            .sub-title {text-align: center; color: #6B7280; margin-bottom: 30px;}
        </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="main-title">🧠 SMART FINANCE AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Sistem Cerdas Manajemen & Analisis Otomatis Keuangan</div>', unsafe_allow_html=True)

    with st.container(border=True):
        st.subheader("🔐 Masuk ke Sistem")
        username = st.text_input("Username", placeholder="Masukkan username Anda...")
        password = st.text_input("Password", type='password', placeholder="Masukkan password Anda...")
        st.markdown("<br>", unsafe_allow_html=True)
        tombol_login = st.button("Masuk Sekarang 🚀", use_container_width=True, type="primary")

    if tombol_login:
        try:
            users = pd.read_sql("SELECT * FROM users", engine)
            cek = users[(users['username'] == username) & (users['password'] == password)]

            if len(cek) > 0:
                st.session_state.login = True
                st.toast("Login Berhasil!", icon="✅")
                st.rerun()
            else:
                st.error("❌ Username atau password salah. Silakan coba lagi.")
        except Exception as e:
            st.error("⚠️ Basis data bermasalah. Silakan periksa file database.py.")