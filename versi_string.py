def bedah_angka_via_string():
    """
    Program untuk mengurai sebuah angka menjadi
    satuan, puluhan, ratusan, dst. (Versi String)
    """
    print("--- Program Pemecah Angka (Satuan, Puluhan, Dst.) ---")
    print("Masukkan 'keluar' atau 'exit' untuk berhenti.\n")

    while True:
        teks_input = input("Masukkan angka yang ingin dibedah: ")

        if teks_input.lower() in ('keluar', 'exit'):
            print("Terima kasih, program berhenti.")
            break

        try:
            angka_input = int(teks_input.replace(".", "").replace(",", ""))
            nilai = abs(angka_input) 

            # --- INI LOGIKA SEDERHANA (VIA STRING) ---
            
            # 1. Ubah angka (int) menjadi teks (string)
            teks_angka = str(nilai)
            
            # 2. Dapatkan total panjang teksnya
            panjang = len(teks_angka)

            # 3. Ambil digit dari KANAN ke KIRI (pakai indeks negatif)
            #    Kita cek 'if panjang >= ...' agar tidak error jika angkanya pendek
            #    Contoh: teks_angka[-1] = karakter paling kanan
            #    Contoh: teks_angka[-2] = karakter kedua dari kanan
            
            satuan       = int(teks_angka[-1]) # -1 pasti selalu ada
            puluhan      = int(teks_angka[-2]) if panjang >= 2 else 0
            ratusan      = int(teks_angka[-3]) if panjang >= 3 else 0
            ribuan       = int(teks_angka[-4]) if panjang >= 4 else 0
            puluh_ribuan = int(teks_angka[-5]) if panjang >= 5 else 0
            ratus_ribuan = int(teks_angka[-6]) if panjang >= 6 else 0
            jutaan       = int(teks_angka[-7]) if panjang >= 7 else 0

            print(jutaan)
            
            # --- AKHIR LOGIKA BARU ---
            

            # --- Tampilkan Hasil (Logika ini tidak perlu diubah) ---
            print(f"\n--- Analisis Angka: {angka_input:,} ---")
            
            if jutaan > 0:
                print(f"Jutaan        : {jutaan}")
            if ratus_ribuan > 0 or jutaan > 0:
                print(f"Ratus Ribuan  : {ratus_ribuan}")
            if puluh_ribuan > 0 or ratus_ribuan > 0 or jutaan > 0:
                print(f"Puluh Ribuan  : {puluh_ribuan}")
            if ribuan > 0 or puluh_ribuan > 0 or ratus_ribuan > 0 or jutaan > 0:
                print(f"Ribuan        : {ribuan}")
            if ratusan > 0 or ribuan > 0 or puluh_ribuan > 0 or ratus_ribuan > 0 or jutaan > 0:
                print(f"Ratusan       : {ratusan}")
                
            print(f"Puluhan       : {puluhan}")
            print(f"Satuan        : {satuan}\n")

        except ValueError:
            print(f"Input '{teks_input}' tidak valid. Harap masukkan angka utuh.\n")

# --- Jalankan program ---
if __name__ == "__main__":
    bedah_angka_via_string()