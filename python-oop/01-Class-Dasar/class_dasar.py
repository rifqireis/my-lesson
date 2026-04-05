# ==========================================
# MATERI: Class (Dasar)
# ==========================================
# Class adalah blueprint (cetak biru) untuk membuat objek.
# Objek adalah "benda" yang punya atribut (data) dan method (aksi).
#
# Anatomi class:
# - __init__    : method spesial yang otomatis dipanggil saat objek dibuat (constructor)
# - self        : referensi ke objek itu sendiri
# - class variable : milik semua objek (berbagi)
# - instance variable: milik masing-masing objek (unik)

class Hero:
    jumlah = 0  # class variable: dihitung bersama oleh semua Hero

    def __init__(self, inputName, inputHealth, inputPower, inputArmor):
        # instance variable: setiap hero punya nilai sendiri
        self.name   = inputName
        self.health = inputHealth
        self.power  = inputPower
        self.armor  = inputArmor
        Hero.jumlah += 1
        print(f'Hero {inputName} dibuat | Total hero: {Hero.jumlah}')

    def siapa(self):
        # void method: tidak mengembalikan nilai (hanya print)
        print("Namaku adalah " + self.name)

    def healthUp(self, up):
        # method dengan argumen: menambah health
        self.health += up

    def getHealth(self):
        # method dengan return: mengembalikan nilai health
        return self.health


hero1 = Hero('Alucard', 100, 10, 5)
hero2 = Hero('Miya',    100, 20, 3)
hero3 = Hero('Tigreal', 100,  5, 10)

hero1.siapa()           # Output: Namaku adalah Alucard
hero2.healthUp(20)      # health Miya jadi 120
print(hero2.getHealth()) # Output: 120


# ==========================================
# KESIMPULAN
# ==========================================
# - Class = template. Objek = hasil jadi dari template itu.
# - __init__ dipanggil otomatis saat kita tulis Hero('nama', ...).
# - self diperlukan di setiap method agar metode bisa akses atribut objeknya sendiri.
# - Class variable (jumlah) dibagi SEMUA objek → berguna untuk menghitung total.
# - Instance variable (name, health, dsb) unik PER objek.

