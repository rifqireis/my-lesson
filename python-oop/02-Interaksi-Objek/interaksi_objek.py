# ==========================================
# MATERI: Latihan Class — Method & Interaksi Antar Objek
# ==========================================
# Latihan membuat method yang melibatkan DUA objek sekaligus (interaksi).
# Contohnya: hero menyerang musuh → dua objek Hero berinteraksi.

class Hero:

    def __init__(self, inputName, inputHealth, inputPower, inputArmor):
        self.name   = inputName
        self.health = inputHealth
        self.power  = inputPower
        self.armor  = inputArmor

    def attack(self, enemy):
        # Hitung damage: power penyerang dikurangi armor musuh
        damage = self.power - enemy.armor
        if damage < 0:
            damage = 0              # armor penuh → tidak ada damage
        enemy.health -= damage

    def getEnemyHealth(self, enemy):
        return enemy.health

    def powerUp(self, up):
        self.power += up


hero1 = Hero('Harley',  100, 30,  8)
hero2 = Hero('Lesley',  100, 50,  5)
hero3 = Hero('Tigreal', 100, 20, 50)

hero1.attack(hero3)
print(hero1.getEnemyHealth(hero3))   # Tigreal kena 30 - 50 = -20 → 0 damage, tetap 100

hero1.powerUp(30)                    # power Harley naik dari 30 → 60
hero1.attack(hero3)
print(hero1.getEnemyHealth(hero3))   # Tikreal kena 60 - 50 = 10 damage → health 90


# ==========================================
# KESIMPULAN
# ==========================================
# - Method bisa menerima objek lain sebagai argumen → interaksi antar objek.
# - attack(enemy): penyerang mengakses atribut enemy (enemy.armor, enemy.health).
# - Selalu cek edge case: misalnya damage negatif (armor > power) → set ke 0.
# - powerUp(): contoh method yang memodifikasi atribut objek sendiri (self.power).