import streamlit as st
import os

# =========================
# CONFIG
# =========================

st.set_page_config(
    page_title="School Cafe",
    page_icon="☕",
    layout="wide"
)

if "admin_login" not in st.session_state:
    st.session_state.admin_login = False

if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

# =========================
# CSS
# =========================

# =========================
# LOGIN ADMIN
# =========================

st.sidebar.title("🔐 Admin")

st.sidebar.write(
    "DEBUG:",
    st.session_state.admin_login
)

if not st.session_state.admin_login:

    username = st.sidebar.text_input(
        "Username"
    )

    password = st.sidebar.text_input(
        "Password",
        type="password"
    )

    if st.sidebar.button("Login"):

        if username == "admin" and password == "123":

            st.session_state.admin_login = True
            st.rerun()

        else:

            st.sidebar.error(
                "Username atau password salah"
            )

if st.session_state.admin_login:

    st.sidebar.success("Admin Login")

    if st.sidebar.button("Logout"):
        st.session_state.admin_login = False
        st.rerun()

    st.title("📊 Dashboard Admin")

    total_pesanan = len(st.session_state.riwayat)

    total_pendapatan = sum(
        p["total"]
        for p in st.session_state.riwayat
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Jumlah Pesanan", total_pesanan)

    with col2:
        st.metric(
            "Pendapatan",
            f"Rp {total_pendapatan:,}"
        )

    st.divider()

    st.subheader("📋 Riwayat Pesanan")

    if st.session_state.riwayat:

        for i, order in enumerate(
            st.session_state.riwayat,
            start=1
        ):

            st.markdown(
                f"### Pesanan #{i}"
            )

            st.write(
                f"Nama: {order['nama']}"
            )

            st.write(
                f"Kelas: {order['kelas']}"
            )

            st.write(
                f"Total: Rp {order['total']:,}"
            )

            for item, data in order["pesanan"].items():

                st.write(
                    f"• {item} x {data['qty']}"
                )

            st.divider()

    else:

        st.info("Belum ada pesanan")

    st.stop()

st.markdown("""
<style>

.stApp {
    background-color: #FFF8F0;
}

/* Hero */
.hero {
    background: linear-gradient(135deg,#5C3D2E,#9C6B44);
    padding: 45px;
    border-radius: 25px;
    text-align: center;
    color: white;
    margin-bottom: 30px;
}

.hero h1,
.hero h3,
.hero p {
    color: white !important;
}

/* Card Menu */
.menu-card {
    background: white;
    border-radius: 20px;
    padding: 25px;
    text-align: center;
    color: #5C3D2E;
    box-shadow: 0 5px 15px rgba(0,0,0,0.08);

    min-height: 180px;

    display: flex;
    flex-direction: column;
    justify-content: center;
}

/* Total */
.total-box {
    background: #8B5E3C;
    color: white;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    font-size: 30px;
    font-weight: bold;
}

/* Tombol */
.stButton > button {
    background: linear-gradient(90deg,#8B5E3C,#C08B5C);
    color: white;
    font-size: 18px;
    font-weight: bold;
    border-radius: 12px;
    height: 55px;
    border: none;
}

/* Label */
.section-title {
    color: #5C3D2E;
    font-size: 28px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================

st.markdown("""
<div class="hero">
    <h1>☕ School Cafe</h1>
    <h3>Tempat Nongkrong dan Jajan Favorit Siswa</h3>
    <p>Pesan makanan favoritmu tanpa perlu antre</p>
</div>
""", unsafe_allow_html=True)

# =========================
# MENU
# =========================

st.markdown(
    '<p class="section-title">⭐ Menu Favorit</p>',
    unsafe_allow_html=True
)
base_dir = os.path.dirname(__file__)

menu = {
    "🍜 Soes": {
        "harga": 5000,
        "gambar": "image/soes.jpeg"
    },
    "🍗 Paket Geprek": {
        "harga": 18000,
        "gambar": "image/paket.jpeg"
    },
    "🍔 Gorengan": {
        "harga": 5000,
        "gambar": "image/jus2.png"
    },
    "🥤 Es Coklat": {
        "harga": 5000,
        "gambar": "image/coklat.jpeg"
    },
    "🥤 Gelato": {
        "harga": 15000,
        "gambar": "image/gelato.jpeg"
    },
    "🧃 Golden Juice": {
        "harga": 12000,
        "gambar": "image/jus2.png"
    }
}

pesanan = {}

menu_items = list(menu.items())

for i in range(0, len(menu_items), 3):

    cols = st.columns(3)

    for col, (nama, item) in zip(
        cols,
        menu_items[i:i+3]
    ):

        harga = item["harga"]
        gambar = item["gambar"]

        with col:
            path_gambar_aman = os.path.join(base_dir, gambar)
            st.image(
                path_gambar_aman,
                #use_container_width=True
                width=300
            )

            st.markdown(
                f"""
                <div class="menu-card">
                    <h2>{nama}</h2>
                    <p style="font-size:28px;
                            color:#8B5E3C;
                            font-weight:bold;">
                        Rp {harga:,}
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

            qty = st.number_input(
                "Jumlah",
                min_value=0,
                value=0,
                key=nama
            )

            if qty > 0:

                pesanan[nama] = {
                    "qty": qty,
                    "harga": harga
                }

st.markdown("<br>", unsafe_allow_html=True)

# =========================
# DATA PEMESAN & KERANJANG
# =========================

left, right = st.columns([2,1])

total = 0

with left:

    st.markdown(
        '<p class="section-title">👨‍🎓 Data Pemesan</p>',
        unsafe_allow_html=True
    )

    nama_siswa = st.text_input(
        "Nama Siswa"
    )

    kelas = st.selectbox(
        "Kelas",
        ["X", "XI", "XII"]
    )

with right:

    st.markdown(
        '<p class="section-title">🛒 Keranjang</p>',
        unsafe_allow_html=True
    )

    if pesanan:

        # Reset total
        total = 0

        # Tampilkan semua item
        for nama, data in pesanan.items():

            subtotal = data["qty"] * data["harga"]
            total += subtotal

            st.markdown(
                f"""
                <div style="
                    background:white;
                    padding:10px;
                    border-radius:10px;
                    margin-bottom:8px;
                    box-shadow:0 2px 5px rgba(0,0,0,0.05);
                ">
                    <span style="
                        color:#5C3D2E;
                        font-weight:bold;
                        font-size:16px;
                    ">
                        ✅ {nama}
                    </span>
                    <br>
                    <span style="color:#8B5E3C;">
                        {data['qty']} x Rp {data['harga']:,}
                    </span>
                    <br>
                    <span style="
                        color:#2E7D32;
                        font-weight:bold;
                    ">
                        Subtotal: Rp {subtotal:,}
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class="total-box">
                💰 Rp {total:,}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown("""
        <div style="
            background:#FFF3CD;
            color:#856404;
            padding:15px;
            border-radius:10px;
            font-weight:bold;
            text-align:center;
        ">
            🛒 Belum ada pesanan
        </div>
        """, unsafe_allow_html=True)

# =========================
# CHECKOUT
# =========================

if st.button(
    "☕ Pesan Sekarang",
    use_container_width=True
):

    if nama_siswa and total > 0:

        st.session_state.riwayat.append({
            "nama": nama_siswa,
            "kelas": kelas,
            "total": total,
            "pesanan": pesanan.copy()
        })

        st.balloons()

        st.markdown("""
        <div style="
        background:#D4EDDA;
        color:#155724;
        padding:15px;
        border-radius:10px;
        font-weight:bold;
        margin-bottom:15px;
        ">
        ✅ Pesanan berhasil dibuat!
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style="
        background:white;
        padding:20px;
        border-radius:15px;
        color:#2D2D2D;
        ">
        <h2>🧾 Struk Pesanan</h2>
        <p><b>Nama:</b> {nama_siswa}</p>
        <p><b>Kelas:</b> {kelas}</p>
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div style="
        background:#F8D7DA;
        color:#721C24;
        padding:15px;
        border-radius:10px;
        font-weight:bold;
        ">
        ❌ Lengkapi data dan pilih menu terlebih dahulu.
        </div>
        """, unsafe_allow_html=True)