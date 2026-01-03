
import bangun_ruang

print("=== MENU BANGUN RUANG ===")
print("1. Kubus")
print("2. Balok")
print("3. Bola")
print("4. Tabung")
print("5. Kerucut")
print("6. Prisma Segitiga")
print("7. Limas Segiempat")
print("8. Limas Segitiga")
print("9. Prisma Segiempat")
print("10. Kerucut Terpancung")
print("11. Keluar")

pilih = int(input("Pilih bangun ruang: "))

if pilih == 1:
    s = float(input("Sisi: "))
    v, l = bangun_ruang.kubus(s)
    print("Volume:", v)
    print("Luas Permukaan:", l)

elif pilih == 2:
    p = float(input("Panjang: "))
    l = float(input("Lebar: "))
    t = float(input("Tinggi: "))
    v, lp = bangun_ruang.balok(p, l, t)
    print("Volume:", v)
    print("Luas Permukaan:", lp)

elif pilih == 3:
    r = float(input("Jari-jari: "))
    v, l = bangun_ruang.bola(r)
    print("Volume:", v)
    print("Luas Permukaan:", l)

elif pilih == 4:
    r = float(input("Jari-jari: "))
    t = float(input("Tinggi: "))
    v, l = bangun_ruang.tabung(r, t)
    print("Volume:", v)
    print("Luas Permukaan:", l)

elif pilih == 5:
    r = float(input("Jari-jari: "))
    t = float(input("Tinggi: "))
    v, l = bangun_ruang.kerucut(r, t)
    print("Volume:", v)
    print("Luas Permukaan:", l)

elif pilih == 6:
    la = float(input("Luas alas segitiga: "))
    t = float(input("Tinggi prisma: "))
    print("Volume:", bangun_ruang.prisma_segitiga(la, t))

elif pilih == 7:
    la = float(input("Luas alas: "))
    t = float(input("Tinggi limas: "))
    print("Volume:", bangun_ruang.limas_segiempat(la, t))

elif pilih == 8:
    la = float(input("Luas alas: "))
    t = float(input("Tinggi limas: "))
    print("Volume:", bangun_ruang.limas_segitiga(la, t))

elif pilih == 9:
    la = float(input("Luas alas: "))
    t = float(input("Tinggi prisma: "))
    print("Volume:", bangun_ruang.prisma_segiempat(la, t))

elif pilih == 10:
    R = float(input("Jari-jari atas: "))
    r = float(input("Jari-jari bawah: "))
    t = float(input("Tinggi: "))
    print("Volume:", bangun_ruang.kerucut_terpancung(R, r, t))

else:
    print("Program selesai")