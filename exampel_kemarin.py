# 1. Minta input dari pengguna
# Kita gunakan try-except untuk menangani jika pengguna memasukkan selain angka
try:
    angka_input = int(input("Masukkan sebuah bilangan (maks 7 digit): "))

    # 2. Proses perhitungan nilai tempat
    # Asumsi berdasarkan contoh, kita batasi hingga 9999
    if 0 <= angka_input <= 9999999:


        # Ambil nilai ribuan
        juta = angka_input // 1000000
        # Hitung sisa setelah diambil ribuannya
        sisa_juta = angka_input % 1000000

        # Ambil nilai ribuan
        ratusan_ribuan = sisa_juta // 100000
        # Hitung sisa setelah diambil ribuannya
        sisa_ratusan_ribuan = sisa_juta % 100000   

        # Ambil nilai ribuan
        puluh_ribuan = sisa_ratusan_ribuan // 10000
        # Hitung sisa setelah diambil ribuannya
        sisa_puluh_ribuan = sisa_ratusan_ribuan % 10000     
    
        # Ambil nilai ribuan
        ribuan = sisa_puluh_ribuan // 1000
        # Hitung sisa setelah diambil ribuannya
        sisa_ribuan = sisa_puluh_ribuan % 1000

        # Ambil nilai ratusan dari sisa_ribuan
        ratusan = sisa_ribuan // 100
        # Hitung sisa setelah diambil ratusannya
        sisa_ratusan = sisa_ribuan % 100

        # Ambil nilai puluhan dari sisa_ratusan
        puluhan = sisa_ratusan // 10
        # Sisa terakhir adalah satuan
        satuan = sisa_ratusan % 10

        # 3. Tampilkan hasil sesuai format
        print(f"\nAnda memasukkan bilangan {angka_input} dimana;")
        print(f"{juta} merupakan juta")
        print(f"{ratusan_ribuan} merupakan ratus ribuan")
        print(f"{puluh_ribuan} merupakan puluh ribuan")
        print(f"{ribuan} merupakan ribuan")
        print(f"{ratusan} merupakan ratusan")
        print(f"{puluhan} merupakan puluhan")
        print(f"{satuan} merupakan satuan")
        
    else:
        print("Harap masukkan bilangan antara 0 dan 9999.")

except ValueError:
    print("Input tidak valid! Harap masukkan angka saja.")