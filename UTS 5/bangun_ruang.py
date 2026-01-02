def volume_kubus(sisi):
    return sisi * sisi * sisi


def volume_balok(panjang, lebar, tinggi):
    return panjang * lebar * tinggi


def volume_tabung(jari_jari, tinggi):
    pi = 3.14
    return pi * jari_jari * jari_jari * tinggi


def volume_kerucut(jari_jari, tinggi):
    pi = 3.14
    return (1 / 3) * pi * jari_jari * jari_jari * tinggi


def volume_bola(jari_jari):
    pi = 3.14
    return (4 / 3) * pi * jari_jari * jari_jari * jari_jari


def volume_prisma_segitiga(luas_alas, tinggi):
    return luas_alas * tinggi


def volume_limas_segiempat(luas_alas, tinggi):
    return (1 / 3) * luas_alas * tinggi


def volume_prisma_segiempat(luas_alas, tinggi):
    return luas_alas * tinggi


def volume_limas_segitiga(luas_alas, tinggi):
    return (1 / 3) * luas_alas * tinggi


def volume_kerucut_terpancung(jari_jari_atas, jari_jari_bawah, tinggi):
    pi = 3.14
    return (1 / 3) * pi * tinggi * (
        (jari_jari_bawah ** 2)
        + (jari_jari_bawah * jari_jari_atas)
        + (jari_jari_atas ** 2)
    )
