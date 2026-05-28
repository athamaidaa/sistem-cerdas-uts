import streamlit as st

if 'login' not in st.session_state or not st.session_state.login:
    st.error("Silakan login terlebih dahulu!")
    st.stop()

st.title("👤 Profile Pengguna")
st.write("Username Aktif: **admin**")
st.write("Sistem: **Smart Finance Management System v2.0**")

st.markdown("---")
if st.button("Logout dari Aplikasi 🚪", use_container_width=True, type="primary"):
    st.session_state.login = False
    st.toast("Berhasil keluar!", icon="ℹ️")
    st.rerun()  # Muat ulang untuk mengunci menu kembali ke form login