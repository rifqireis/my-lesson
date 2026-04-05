# ==========================================
# MATERI: Inheritance — Latihan Class Jam
# ==========================================
# Studi kasus: konversi satuan waktu menggunakan class.
# Class Jam berisi representasi waktu (jam:menit:detik).
# Class Detik mewarisi Jam dan menambahkan fitur konversi dari total detik.

class Jam:
    def __init__(self, detik, menit, jam):
        self.detik = detik
        self.menit = menit
        self.jam   = jam

        # Normalisasi: ubah detik berlebih menjadi menit
        while self.detik > 60:
            self.menit += 1
            self.detik -= 60
        # Normalisasi: ubah menit berlebih menjadi jam
        while self.menit > 60:
            self.jam   += 1
            self.menit -= 60

    def moveJam(self, tambahJam):
        # Tambahkan sejumlah jam ke waktu saat ini
        self.jam += tambahJam
        return self.jam

    def tampilkanWaktu(self):
        return f"{self.jam}:{self.menit}:{self.detik}"


class Detik(Jam):
    def __init__(self, detik, menit, jam):
        # Override __init__: mulai dari nol, tidak pakai parent __init__
        self.detik = 0
        self.menit = 0
        self.jam   = 0

    def setTime(self, detik):
        # Tambahkan sejumlah detik lalu konversi ke format jam:menit:detik
        self.detik += detik

        while self.detik > 60:
            self.menit += 1
            self.detik -= 60
            while self.menit > 60:
                self.jam   += 1
                self.menit -= 60

        return f"{self.jam}:{self.menit}:{self.detik}"


# Demo Jam
# jamku = Jam(3600, 3, 12)
# print(jamku.tampilkanWaktu())
# jamku.moveJam(int(input("Masukkan jam yang ingin ditambah: ")))
# print(jamku.tampilkanWaktu())

# Demo Detik (konversi detik ke jam:menit:detik)
new_conversion = Detik(0, 0, 0)
total_detik = int(input("Masukkan total detik: "))
print(new_conversion.setTime(total_detik))


# ==========================================
# KESIMPULAN
# ==========================================
# - Class Jam: constructor otomatis normalisasi detik & menit yang berlebihan.
# - Class Detik mewarisi Jam (inheritance), tapi meng-override __init__ sendiri.
# - setTime(): tambahkan detik dan konversi ke format jam:menit:detik secara bertahap.
# - Inheritance berguna untuk berbagi struktur (tampilkanWaktu, moveJam) sambil
#   menambahkan/mengubah perilaku di subclass (Detik punya setTime yang beda).