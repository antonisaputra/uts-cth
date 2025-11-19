def bedah_angka_per_digit():
    """
    Program untuk mengurai sebuah angka menjadi
    satuan, puluhan, ratusan, dst.
    """
    print("--- Program Pemecah Angka (Satuan, Puluhan, Dst.) ---")
    print("Masukkan 'keluar' atau 'exit' untuk berhenti.\n")

    while True:
        teks_input = input("Masukkan angka yang ingin dibedah: ")

        if teks_input.lower() in ('keluar', 'exit'):
            print("Terima kasih, program berhenti.")
            break

        try:
            # Bersihkan input (misal "1.000") dan jadikan angka
            angka_input = int(teks_input.replace(".", "").replace(",", ""))
            
            # Kita gunakan nilai absolut (positif) untuk perhitungan
            nilai = abs(angka_input) 

            # --- INI LOGIKA INTINYA ---
            # Kita gunakan kombinasi operator:
            # % 10 (Modulo) = "Ambil sisa bagi 10" (ini akan jadi digit paling kanan)
            # // 10 (Floor Division) = "Bagi 10 dan bulatkan ke bawah" (ini "menghapus" digit paling kanan)
            
            satuan = nilai % 10
            puluhan = (nilai // 10) % 10
            ratusan = (nilai // 100) % 10
            ribuan = (nilai // 1000) % 10
            puluh_ribuan = (nilai // 10000) % 10
            ratus_ribuan = (nilai // 100000) % 10
            jutaan = (nilai // 1000000) % 10
            
            # --- Tampilkan Hasil ---
            print(f"\n--- Analisis Angka: {angka_input:,} ---")
            
            # Kita tampilkan dari yang terbesar agar rapi
            # Anda bisa tambahkan "Milyaran" atau "Triliunan" dengan pola yang sama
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
    bedah_angka_per_digit()