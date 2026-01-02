from bangun_ruang import *

print("=== MENU VOLUME BANGUN RUANG ===")
print("1. Kubus")
print("2. Balok")
print("3. Tabung")
print("4. Kerucut")
print("5. Bola")
print("6. Prisma Segitiga")
print("7. Limas Segiempat")
print("8. Prisma Segiempat")
print("9. Limas Segitiga")
print("10. Kerucut Terpancung")

pilihan = int(input("Masukkan pilihan (1-10): "))

if pilihan == 1:
    sisi = float(input("Masukkan sisi: "))
    print("Volume Kubus =", volume_kubus(sisi))

elif pilihan == 2:
    panjang = float(input("Masukkan panjang: "))
    lebar = float(input("Masukkan lebar: "))
    tinggi = float(input("Masukkan tinggi: "))
    print("Volume Balok =", volume_balok(panjang, lebar, tinggi))

elif pilihan == 3:
    jari_jari = float(input("Masukkan jari-jari: "))
    tinggi = float(input("Masukkan tinggi: "))
    print("Volume Tabung =", volume_tabung(jari_jari, tinggi))

elif pilihan == 4:
    jari_jari = float(input("Masukkan jari-jari: "))
    tinggi = float(input("Masukkan tinggi: "))
    print("Volume Kerucut =", volume_kerucut(jari_jari, tinggi))

elif pilihan == 5:
    jari_jari = float(input("Masukkan jari-jari: "))
    print("Volume Bola =", volume_bola(jari_jari))

elif pilihan == 6:
    luas_alas = float(input("Masukkan luas alas: "))
    tinggi = float(input("Masukkan tinggi: "))
    print("Volume Prisma Segitiga =", volume_prisma_segitiga(luas_alas, tinggi))

elif pilihan == 7:
    luas_alas = float(input("Masukkan luas alas: "))
    tinggi = float(input("Masukkan tinggi: "))
    print("Volume Limas Segiempat =", volume_limas_segiempat(luas_alas, tinggi))

elif pilihan == 8:
    luas_alas = float(input("Masukkan luas alas: "))
    tinggi = float(input("Masukkan tinggi: "))
    print("Volume Prisma Segiempat =", volume_prisma_segiempat(luas_alas, tinggi))

elif pilihan == 9:
    luas_alas = float(input("Masukkan luas alas: "))
    tinggi = float(input("Masukkan tinggi: "))
    print("Volume Limas Segitiga =", volume_limas_segitiga(luas_alas, tinggi))

elif pilihan == 10:
    jari_jari_atas = float(input("Masukkan jari-jari atas: "))
    jari_jari_bawah = float(input("Masukkan jari-jari bawah: "))
    tinggi = float(input("Masukkan tinggi: "))
    print("Volume Kerucut Terpancung =", volume_kerucut_terpancung(
        jari_jari_atas, jari_jari_bawah, tinggi
    ))

else:
    print("Pilihan tidak tersedia")
