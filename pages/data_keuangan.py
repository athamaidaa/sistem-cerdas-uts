import streamlit as st
import pandas as pd
from database import engine
from sqlalchemy import text

if 'login' not in st.session_state or not st.session_state.login:
    st.error("Silakan login terlebih dahulu!")
    st.stop()

st.title("📋 Manajemen Data Keuangan (CRUD)")
st.markdown("Kelola riwayat data transaksi keuangan terdaftar Anda di bawah ini.")
st.markdown("---")

query = "SELECT rowid as id, bulan, pemasukan, pengeluaran, kategori FROM keuangan"
df = pd.read_sql(query, engine)

if df.empty:
    st.info("💡 Belum ada data transaksi. Silakan tambahkan data di menu **Tambah Data**.")
else:
    df['pemasukan'] = pd.to_numeric(df['pemasukan'], errors='coerce').fillna(0)
    df['pengeluaran'] = pd.to_numeric(df['pengeluaran'], errors='coerce').fillna(0)

    st.subheader("Format Tabel Transaksi")
    df_display = df.copy()
    df_display['pemasukan'] = df_display['pemasukan'].map('Rp {:,.0f}'.format)
    df_display['pengeluaran'] = df_display['pengeluaran'].map('Rp {:,.0f}'.format)
    st.dataframe(df_display, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    col_update, col_delete = st.columns(2)
    
    with col_update:
        with st.container(border=True):
            st.subheader("✏️ Edit / Update Transaksi")
            id_pilihan_update = st.selectbox("Pilih ID data yang ingin diubah:", df['id'].tolist(), key="select_update")
            data_lama = df[df['id'] == id_pilihan_update].iloc[0]
            
            with st.form("form_update", clear_on_submit=False):
                list_bulan = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
                default_bulan = list_bulan.index(data_lama['bulan']) if data_lama['bulan'] in list_bulan else 0
                bulan_baru = st.selectbox("Ubah Bulan:", list_bulan, index=default_bulan)
                
                default_jenis = "Pemasukan" if data_lama['pemasukan'] > 0 else "Pengeluaran"
                jenis_baru = st.radio("Ubah Jenis:", ["Pemasukan", "Pengeluaran"], index=0 if default_jenis == "Pemasukan" else 1, horizontal=True)
                
                nominal_lama = int(data_lama['pemasukan'] if default_jenis == "Pemasukan" else data_lama['pengeluaran'])
                nominal_baru = st.number_input("Ubah Nominal (Rp):", min_value=0, value=nominal_lama, step=10000, format="%d")
                
                list_kategori = ["Gaji", "Makanan", "Transportasi", "Gaya Hidup", "Tagihan", "Lain-lain"]
                default_kat = list_kategori.index(data_lama['kategori']) if data_lama['kategori'] in list_kategori else 0
                kategori_baru = st.selectbox("Ubah Kategori:", list_kategori, index=default_kat)
                
                btn_update = st.form_submit_button("Simpan Perubahan ✅", use_container_width=True)
            
            if btn_update:
                pemasukan_val = nominal_baru if jenis_baru == "Pemasukan" else 0
                pengeluaran_val = nominal_baru if jenis_baru == "Pengeluaran" else 0
                with engine.connect() as conn:
                    stmt = text("UPDATE keuangan SET bulan = :bulan, pemasukan = :pemasukan, pengeluaran = :pengeluaran, kategori = :kategori WHERE rowid = :id")
                    conn.execute(stmt, {"bulan": bulan_baru, "pemasukan": pemasukan_val, "pengeluaran": pengeluaran_val, "kategori": kategori_baru, "id": id_pilihan_update})
                    conn.commit()
                st.toast("Data sukses diperbarui!", icon="🔄")
                st.rerun()

    with col_delete:
        with st.container(border=True):
            st.subheader("🗑️ Hapus / Delete Transaksi")
            id_pilihan_hapus = st.selectbox("Pilih ID data yang ingin dihapus:", df['id'].tolist(), key="select_delete")
            data_hapus = df[df['id'] == id_pilihan_hapus].iloc[0]
            nominal_hapus = data_hapus['pemasukan'] if data_hapus['pemasukan'] > 0 else data_hapus['pengeluaran']
            
            st.warning(f"Hapus data **ID {id_pilihan_hapus}**? (Rp {nominal_hapus:,.0f})")
            btn_delete = st.button("Hapus Data Permanen 🛑", use_container_width=True, type="primary")
            
            if btn_delete:
                with engine.connect() as conn:
                    stmt = text("DELETE FROM keuangan WHERE rowid = :id")
                    conn.execute(stmt, {"id": id_pilihan_hapus})
                    conn.commit()
                st.toast("Data sukses dihapus!", icon="🗑️")
                st.rerun()