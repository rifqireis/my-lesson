# ==========================================
# MATERI: Inheritance (Pewarisan)
# ==========================================
# Inheritance memungkinkan sebuah class "mewarisi" atribut dan method dari class lain.
# Class induk (parent) = class yang diwarisi.
# Class anak (child)   = class yang mewarisi.
#
# Manfaat: tidak perlu tulis ulang kode yang sama → hemat, rapi, mudah dikelola.

class Hero:  # Parent class

    def __init__(self, name, health):
        self.name   = name
        self.health = health


# Subclass: mewarisi semua atribut dan method dari Hero
class Mage(Hero):
    pass   # belum ada tambahan → sama persis dengan Hero

class Fighter(Hero):
    pass

class Assasin(Hero):
    pass


alucard  = Fighter("Alucard",  100)
harley   = Mage("Harley",     100)
lancelot = Assasin("Lancelot", 100)

print(alucard.name)    # Output: Alucard  (diwariskan dari Hero)
print(harley.health)   # Output: 100      (diwariskan dari Hero)


# ==========================================
# KESIMPULAN
# ==========================================
# - Inheritance: child class otomatis punya semua atribut & method dari parent class.
# - Sintaks: class NamaAnak(NamaInduk):
# - Gunakan 'pass' jika child class belum punya tambahan apapun.
# - Langkah selanjutnya: tambahkan method/atribut khusus di masing-masing subclass
#   (misal: Mage punya skill_magic, Fighter punya combo_attack, dsb).
# - Konsep lanjutan: override (timpa method parent) dan super() (panggil method parent).