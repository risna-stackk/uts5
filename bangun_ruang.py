import math

# 1. Kubus
def kubus(s):
    volume = s ** 3
    luas = 6 * s * s
    return volume, luas

# 2. Balok
def balok(p, l, t):
    volume = p * l * t
    luas = 2 * (p*l + p*t + l*t)
    return volume, luas

# 3. Bola
def bola(r):
    volume = (4/3) * math.pi * r**3
    luas = 4 * math.pi * r**2
    return volume, luas

# 4. Tabung
def tabung(r, t):
    volume = math.pi * r**2 * t
    luas = 2 * math.pi * r * (r + t)
    return volume, luas

# 5. Kerucut
def kerucut(r, t):
    s = math.sqrt(r*r + t*t)
    volume = (1/3) * math.pi * r*r * t
    luas = math.pi * r * (r + s)
    return volume, luas

# 6. Prisma Segitiga
def prisma_segitiga(luas_alas, tinggi):
    volume = luas_alas * tinggi
    return volume

# 7. Limas Segiempat
def limas_segiempat(luas_alas, tinggi):
    volume = (1/3) * luas_alas * tinggi
    return volume

# 8. Limas Segitiga
def limas_segitiga(luas_alas, tinggi):
    volume = (1/3) * luas_alas * tinggi
    return volume

# 9. Prisma Segiempat
def prisma_segiempat(luas_alas, tinggi):
    volume = luas_alas * tinggi
    return volume

# 10. Kerucut Terpancung
def kerucut_terpancung(R, r, t):
    volume = (1/3) * math.pi * t * (R*R + R*r + r*r)
    return volume