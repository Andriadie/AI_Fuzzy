import streamlit as st

# ini judul
st.title("Sistem Optimasi Produksi Pakaian")
st.subheader("Metode Fuzzy Tsukamoto")

# ini utk input data set
penjualan = st.number_input("Masukkan Jumlah Penjualan: ", min_value=0.0)
persediaan = st.number_input("Masukkan Jumlah Persediaan: ", min_value=0.0)

# ini fungsi fuzzifikasi
# FUZZIFIKASI PENJUALAN
def fuzzifikasi_penjualan(x):
        # PENJUALAN SEDIKIT (turun 100-400)
        if x<=100:
            mu_jual_sedikit=1
        elif 100<x<400:
            mu_jual_sedikit= (400-x)/(400-100)
        else: 
            mu_jual_sedikit=0

        # PENJUALAN SEDANG (naik 300-500, urun 500-700)
        if 300 < x <= 500: 
            mu_jual_sedang = (x - 300) / (500 - 300)
        elif 500 < x < 700: 
            mu_jual_sedang = (700 - x) / (700 - 500)
        else: 
            mu_jual_sedang = 0

        # PENJUALAN BANYAK (naik 600-900)
        if x <= 600: 
            mu_jual_banyak = 0
        elif 600 < x < 900: 
            mu_jual_banyak = (x - 600) / (900 - 600)
        else: 
            mu_jual_banyak = 1
        
        return mu_jual_sedikit, mu_jual_sedang, mu_jual_banyak

    # FUZZIFIKASI PERSEDIAAN
def fuzzifikasi_persediaan(y):
        # PERSEDIAAAN SEDIKIT (turun 100-500)
        if y<=100:
            mu_stok_sedikit=1
        elif 100<y<500:
            mu_stok_sedikit= (500-y)/(500-100)
        else: 
            mu_stok_sedikit=0

        # PERSEDIAAN BANYAK (naik 100-500)
        if y <= 100: 
            mu_stok_banyak = 0
        elif 100 < y < 500: 
            mu_stok_banyak = (y - 100) / (500 - 100)
        else: 
            mu_stok_banyak = 1

        return mu_stok_sedikit, mu_stok_banyak

# 3. Ini tombol untuk mulai ngitung
if st.button("Hitung Produksi"):
    st.write(f"Menghitung hasil untuk Penjualan: {penjualan} dan Persediaan: {persediaan}")

    

    # memanggil variabel2 yang ada di fungsi
    mu_jual_sedikit, mu_jual_sedang, mu_jual_banyak = fuzzifikasi_penjualan(penjualan)
    mu_stok_sedikit, mu_stok_banyak = fuzzifikasi_persediaan(persediaan)

    # ini adalah rentang produksi (300 berkurang, 1200 bertambah)
    z_min=200
    z_max=1000


    # R1: IF Penjualan Banyak AND Persediaan Banyak THEN Produksi Bertambah
    a1 = min(mu_jual_banyak, mu_stok_banyak)
    z1 = z_min + (a1 * (z_max - z_min))

    # R2: IF Penjualan Banyak AND Persediaan Sedikit THEN Produksi Bertambah
    a2 = min(mu_jual_banyak, mu_stok_sedikit)
    z2 = z_min + (a2 * (z_max - z_min))

    # R3: IF Penjualan Sedang AND Persediaan Banyak THEN Produksi Berkurang
    a3 = min(mu_jual_sedang, mu_stok_banyak)
    z3 = z_max - (a3 * (z_max - z_min))

    # R4: IF Penjualan Sedang AND Persediaan Sedikit THEN Produksi Bertambah
    a4 = min(mu_jual_sedang, mu_stok_sedikit)
    z4 = z_min + (a4 * (z_max - z_min))

    # R5: IF Penjualan Sedikit AND Persediaan Banyak THEN Produksi Berkurang
    a5 = min(mu_jual_sedikit, mu_stok_banyak)
    z5 = z_max - (a5 * (z_max - z_min))

    # R6: IF Penjualan Sedikit AND Persediaan Sedikit THEN Produksi Berkurang
    a6 = min(mu_jual_sedikit, mu_stok_sedikit)
    z6 = z_max - (a6 * (z_max - z_min))

    # Defuzzifikasi Tsukamoto
    total_az = (a1*z1 + a2*z2 + a3*z3 + a4*z4 + a5*z5 + a6*z6)
    total_a = (a1 + a2 + a3 + a4 + a5 + a6)

    if total_a > 0:
        hasil_akhir = total_az / total_a
    else:
        hasil_akhir = 0

    st.success(f"Rekomendasi Jumlah Produksi: {hasil_akhir:.0f} Pakaian")
    # untuk liat proses di balik layar
    with st.expander("Lihat Detail Perhitungan Fuzzy"):
        st.write(f"Derajat Penjualan: Sedikit({mu_jual_sedikit:.2f}), Sedang({mu_jual_sedang:.2f}), Banyak({mu_jual_banyak:.2f})")
        st.write(f"Derajat Persediaan: Sedikit({mu_stok_sedikit:.2f}), Banyak({mu_stok_banyak:.2f})")
        st.write(f"Total Alpha Predikat: {total_a:.2f}")