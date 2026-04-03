import streamlit as st

st.title("Sistem Optimasi Produksi Pakaian")
st.subheader("Metode Fuzzy Tsukamoto (Sesuai Grafik)")

# Input Data
penjualan = st.number_input("Masukkan Jumlah Penjualan: ", min_value=0.0)
persediaan = st.number_input("Masukkan Jumlah Persediaan: ", min_value=0.0)

# --- FUZZIFIKASI PENJUALAN ---
def fuzzifikasi_penjualan(x):
    # Sedikit: Turun dari 10 ke 100 (Berdasarkan garis miring di grafik)
    if x <= 10:
        mu_sedikit = 1
    elif 10 < x < 100:
        mu_sedikit = (100 - x) / (100 - 10)
    else:
        mu_sedikit = 0

    # Sedang: Naik 90-570, Turun 570-1050
    if 90 < x <= 570:
        mu_sedang = (x - 90) / (570 - 90)
    elif 570 < x < 1050:
        mu_sedang = (1050 - x) / (1050 - 570)
    else:
        mu_sedang = 0

    # Banyak: Naik dari 1000 ke 1100
    if x <= 1000:
        mu_banyak = 0
    elif 1000 < x < 1100:
        mu_banyak = (x - 1000) / (1100 - 1000)
    else:
        mu_banyak = 1
        
    return mu_sedikit, mu_sedang, mu_banyak

# --- FUZZIFIKASI PERSEDIAAN ---
def fuzzifikasi_persediaan(y):
    # Sedikit: Turun dari 250 ke 1500
    if y <= 250:
        mu_stok_sedikit = 1
    elif 250 < y < 1500:
        mu_stok_sedikit = (1500 - y) / (1500 - 250)
    else:
        mu_stok_sedikit = 0

    # Banyak: Naik dari 250 ke 1500
    if y <= 250:
        mu_stok_banyak = 0
    elif 250 < y < 1500:
        mu_stok_banyak = (y - 250) / (1500 - 250)
    else:
        mu_stok_banyak = 1

    return mu_stok_sedikit, mu_stok_banyak

# --- FUNGSI INFERENSI (Mencari Z) ---
# Mengikuti rumus Tsukamoto: 
# Berkurang: z = 1200 - (alpha * (1200 - 300))
# Bertambah: z = (alpha * (1200 - 300)) + 300

def hitung_z_berkurang(alpha):
    return 1200 - (alpha * (1200 - 300))

def hitung_z_bertambah(alpha):
    return (alpha * (1200 - 300)) + 300

# Tombol Hitung
if st.button("Hitung Produksi"):
    mu_j_sdkt, mu_j_sdng, mu_j_bnyk = fuzzifikasi_penjualan(penjualan)
    mu_s_sdkt, mu_s_bnyk = fuzzifikasi_persediaan(persediaan)

    # R1: IF Penjualan Banyak AND Persediaan Banyak THEN Produksi Bertambah
    a1 = min(mu_j_bnyk, mu_s_bnyk)
    z1 = hitung_z_bertambah(a1)

    # R2: IF Penjualan Banyak AND Persediaan Sedikit THEN Produksi Bertambah
    a2 = min(mu_j_bnyk, mu_s_sdkt)
    z2 = hitung_z_bertambah(a2)

    # R3: IF Penjualan Sedang AND Persediaan Banyak THEN Produksi Berkurang
    a3 = min(mu_j_sdng, mu_s_bnyk)
    z3 = hitung_z_berkurang(a3)

    # R4: IF Penjualan Sedang AND Persediaan Sedikit THEN Produksi Bertambah
    a4 = min(mu_j_sdng, mu_s_sdkt)
    z4 = hitung_z_bertambah(a4)

    # R5: IF Penjualan Sedikit AND Persediaan Banyak THEN Produksi Berkurang
    a5 = min(mu_j_sdkt, mu_s_bnyk)
    z5 = hitung_z_berkurang(a5)

    # R6: IF Penjualan Sedikit AND Persediaan Sedikit THEN Produksi Berkurang
    a6 = min(mu_j_sdkt, mu_s_sdkt)
    z6 = hitung_z_berkurang(a6)

    # Defuzzifikasi
    total_az = (a1*z1 + a2*z2 + a3*z3 + a4*z4 + a5*z5 + a6*z6)
    total_a = (a1 + a2 + a3 + a4 + a5 + a6)

    if total_a > 0:
        hasil_akhir = total_az / total_a
        st.success(f"Rekomendasi Jumlah Produksi: {hasil_akhir:.0f} Pakaian")
    else:
        st.error("Tidak ada aturan yang terpenuhi (Alpha 0)")

    # Detail Perhitungan
    with st.expander("Lihat Detail Perhitungan"):
        st.write(f"**Derajat Keanggotaan Penjualan:**")
        st.write(f"Sedikit: {mu_j_sdkt:.2f}, Sedang: {mu_j_sdng:.2f}, Banyak: {mu_j_bnyk:.2f}")
        st.write(f"**Derajat Keanggotaan Persediaan:**")
        st.write(f"Sedikit: {mu_s_sdkt:.2f}, Banyak: {mu_s_bnyk:.2f}")