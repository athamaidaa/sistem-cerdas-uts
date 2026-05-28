from sqlalchemy import create_engine
import pandas as pd

engine = create_engine('sqlite:///keuangan.db')

# =========================
# DATABASE USER
# =========================
try:
    pd.read_sql("SELECT * FROM users", engine)
except:
    users = pd.DataFrame({
        'username': ['admin'],
        'password': ['admin123']
    })

    users.to_sql('users', engine, index=False)

# =========================
# DATABASE KEUANGAN
# =========================
try:
    pd.read_sql("SELECT * FROM keuangan", engine)
except:
    data = pd.DataFrame(columns=[\
        'bulan',\
        'pemasukan',\
        'pengeluaran',\
        'kategori'\
    ])

    data.to_sql('keuangan', engine, index=False)