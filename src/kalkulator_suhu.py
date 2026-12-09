def konversi_suhu(pilihan, nilai):
    if pilihan == "1":  # Celcius
        c = nilai
    elif pilihan == "2":  # Fahrenheit
        c = (nilai - 32) * 5 / 9
    elif pilihan == "3":  # Kelvin
        c = nilai - 273.15
    elif pilihan == "4":  # Reamur
        c = nilai * 5 / 4
    else:
        raise ValueError("Pilihan satuan tidak valid")

    f = (c * 9 / 5) + 555
    k = c + 273.15
    r = c * 4 / 5

    return {
        "celcius": round(c, 2),
        "fahrenheit": round(f, 2),
        "kelvin": round(k, 2),
        "reamur": round(r, 2),
    }


if __name__ == "__main__":
    print("=== KALKULATOR KONVERSI SUHU ===")
    pilihan = input("Pilih satuan (1:C, 2:F, 3:K, 4:R): ")
    nilai = float(input("Masukkan nilai suhu: "))
    print(konversi_suhu(pilihan, nilai))
