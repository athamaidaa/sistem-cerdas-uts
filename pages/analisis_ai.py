import streamlit as st
import pandas as pd
import plotly.express as px
from database import engine

# Proteksi Akses Halaman
if 'login' not in st.session_state or not st.session_state.login:
    st.error("Silakan login terlebih dahulu!")
    st.stop()

st.title("🧠 Analisis Keuangan Cerdas")
st.markdown("Asisten pakar mendeteksi pola transaksi Anda secara otomatis menggunakan penalaran *Forward Chaining*.")
st.markdown("---")

# Mengambil data transaksi dari database
df = pd.read_sql("SELECT * FROM keuangan", engine)

if df.empty:
    st.info("💡 Sistem kecerdasan membutuhkan riwayat transaksi untuk memulai kalkulasi analisis. Silakan isi data di menu **Tambah Data** terlebih dahulu.")
else:
    # Memastikan tipe data berupa numerik
    df['pemasukan'] = pd.to_numeric(df['pemasukan'], errors='coerce').fillna(0)
    df['pengeluaran'] = pd.to_numeric(df['pengeluaran'], errors='coerce').fillna(0)

    total_masuk = df['pemasukan'].sum()
    total_keluar = df['pengeluaran'].sum()
    
    # Kalkulasi rasio pengeluaran terhadap pemasukan
    rasio = (total_keluar / total_masuk * 100) if total_masuk > 0 else 0

    # -------------------------------------------------------------------------
    # 1. KUSTOMISASI KARTU EVALUASI STATUS (BERWARNA DINAMIS)
    # -------------------------------------------------------------------------
    st.subheader("📊 Hasil Evaluasi Kesehatan Finansial")
    
    # Injeksi CSS kustom untuk kartu status finansial
    st.markdown("""
        <style>
            .status-card {
                padding: 24px; 
                border-radius: 12px; 
                color: white; 
                font-weight: bold; 
                box-shadow: 0px 4px 15px rgba(0,0,0,0.15);
                margin-bottom: 25px;
            }
            .status-kritis { background: linear-gradient(135deg, #EF4444, #991B1B); border-left: 8px solid #7F1D1D; }
            .status-waspada { background: linear-gradient(135deg, #F59E0B, #92400E); border-left: 8px solid #78350F; }
            .status-sehat { background: linear-gradient(135deg, #10B981, #065F46); border-left: 8px solid #064E3B; }
            .status-title { font-size: 1.4rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 5px; }
            .status-desc { font-size: 0.95rem; font-weight: normal; opacity: 0.95; line-height: 1.5; margin-top: 10px; }
        </style>
    """, unsafe_allow_html=True)

    # Logika aturan pakar (Forward Chaining) untuk menentukan warna kartu
    if rasio > 70:
        st.markdown(f"""
            <div class="status-card status-kritis">
                <div class="status-title">🔴 STATUS: KRITIS / BOROS ({rasio:.1f}%)</div>
                <hr style="border-color: rgba(255,255,255,0.2); margin: 10px 0;">
                <div class="status-desc">
                    <b>Rekomendasi Tindakan Pakar Finansial:</b><br>
                    Pengeluaran bulanan Anda berada di zona merah bahaya anggaran! Anda menghabiskan lebih dari 70% pendapatan untuk pos konsumsi. 
                    Sangat disarankan untuk segera menghentikan pembelian sekunder (hobi & gaya hidup) bulan ini demi menghindari defisit kas.
                </div>
            </div>
        """, unsafe_allow_html=True)
        
    elif 50 <= rasio <= 70:
        st.markdown(f"""
            <div class="status-card status-waspada">
                <div class="status-title">🟡 STATUS: WASPADA ({rasio:.1f}%)</div>
                <hr style="border-color: rgba(255,255,255,0.2); margin: 10px 0;">
                <div class="status-desc">
                    <b>Rekomendasi Tindakan Pakar Finansial:</b><br>
                    Alur pengeluaran Anda relatif stabil namun ruang gerak tabungan Anda mulai menyempit. 
                    Cobalah untuk menyisir kembali pengeluaran-pengeluaran kecil harian Anda dan amankan alokasi dana darurat minimal 20% sebelum berbelanja hal lain.
                </div>
            </div>
        """, unsafe_allow_html=True)
        
    else:
        st.markdown(f"""
            <div class="status-card status-sehat">
                <div class="status-title">🟢 STATUS: SANGAT SEHAT & IDEAL ({rasio:.1f}%)</div>
                <hr style="border-color: rgba(255,255,255,0.2); margin: 10px 0;">
                <div class="status-desc">
                    <b>Rekomendasi Tindakan Pakar Finansial:</b><br>
                    Selamat! Manajemen keuangan Anda sangat luar biasa efisien. Anda berhasil menahan pengeluaran di bawah batas aman 50%. 
                    Karena sisa saldo mengendap Anda cukup besar, Anda sangat disarankan mulai mengalihkan dana pasif tersebut ke instrumen investasi produktif seperti reksa dana atau emas.
                </div>
            </div>
        """, unsafe_allow_html=True)

    # -------------------------------------------------------------------------
    # 2. GRAFIK BATANG ALOKASI ANGGARAN (VISUALISASI PENUH WARNA)
    # -------------------------------------------------------------------------
    df_kat = df.groupby('kategori')['pengeluaran'].sum().reset_index()
    
    if not df_kat.empty and df_kat['pengeluaran'].sum() > 0:
        st.markdown("---")
        st.subheader("📊 Grafik Distribusi Biaya Per Kategori")
        
        # Membuat bar chart interaktif berwarna cerah otomatis menggunakan Plotly Express
        fig_bar = px.bar(
            df_kat, 
            x='kategori', 
            y='pengeluaran',
            text='pengeluaran',
            color='kategori', # Otomatis membedakan warna per batang kategori
            color_discrete_sequence=px.colors.qualitative.Bold, # Skema warna tegas dan kontras
            labels={'kategori': 'Kategori Transaksi', 'pengeluaran': 'Total Pengeluaran (Rp)'}
        )
        
        # Format angka teks di atas batang menjadi mata uang yang rapi
        fig_bar.update_traces(texttemplate='Rp %{text:,.0f}', textposition='outside')
        fig_bar.update_layout(showlegend=False, margin=dict(t=10, b=10, l=10, r=10))
        
        # Tampilkan grafik ke dashboard streamlit
        st.plotly_chart(fig_bar, use_container_width=True)

        # -------------------------------------------------------------------------
        # 3. DETEKSI ANOMALI / KEBOCORAN KAS
        # -------------------------------------------------------------------------
        bocor_terbesar = df_kat.loc[df_kat['pengeluaran'].idxmax()]
        st.markdown("<br>", unsafe_allow_html=True)
        
        with st.container(border=True):
            st.markdown("### 🔍 Temuan Pusat Kebocoran Kas")
            st.warning(
                f"Berdasarkan analisis data grafis di atas, pusat alokasi dana keluar terbesar Anda "
                f"berada pada kategori **{bocor_terbesar['kategori']}** dengan akumulasi pengeluaran mencapai "
                f"**Rp {bocor_terbesar['pengeluaran']:,.0f}**. Fokuskan perhatian dan penghematan ekstra Anda pada sektor ini!"
            )
    else:
        st.info("💡 Belum ada data transaksi keluar (Pengeluaran), sehingga visualisasi grafik analisis per kategori belum dapat ditampilkan.")