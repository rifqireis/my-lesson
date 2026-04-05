# ==========================================
# MATERI: Latihan Enkapsulasi Penuh
# ==========================================
# Enkapsulasi: sembunyikan data internal, kontrol akses lewat method.
# Di sini kita buat sistem battle Hero dengan mekanik level-up otomatis!

import time

class Hero:

    def __init__(self, name, health, power, armor):
        self.__name   = name
        self.__health = health
        self.__power  = power
        self.__armor  = armor
        self.__level  = 1
        self.__exp    = 0

    @property
    def info(self):
        # Menampilkan semua stats hero (getter)
        return (f"Nama\t:{self.__name}\n"
                f"Health\t:{self.__health:.1f}\n"
                f"Power\t:{self.__power:.1f}\n"
                f"Armor\t:{self.__armor:.1f}\n"
                f"Level\t:{self.__level}\n"
                f"Exp\t:{self.__exp}")

    @property
    def health(self):
        return self.__health

    @health.setter
    def health(self, new_input):
        # Validasi: health tidak boleh negatif
        self.__health = max(0, new_input)

    def attack(self, enemy_hero):
        # Hitung damage dan serang musuh
        damage = self.__power - enemy_hero.__armor
        damage = max(0, damage)  # damage minimal 0

        self.__exp += 300                           # dapatkan EXP setiap serangan
        self.gain_level()                           # cek apakah naik level

        enemy_hero.health -= damage                 # kurangi health musuh
        enemy_hero.__armor -= enemy_hero.__armor * 0.2  # armor musuh berkurang 20%

        print(f"{self.__name} menyerang {enemy_hero.__name} | Damage: {damage}")

    def gain_level(self):
        # Naik level jika EXP sudah cukup (>=500)
        health_up = self.__health * self.__level * 0.5
        power_up  = self.__power  * self.__level * 0.4
        armor_up  = self.__armor  * self.__level * 0.2

        while self.__exp >= 500:
            self.__health += health_up
            self.__power  += power_up
            self.__armor  += armor_up
            self.__level  += 1
            self.__exp    -= 500


hero1 = Hero('Alucard', 100, 30, 10)
hero2 = Hero('Tigreal', 100, 10, 30)

for i in range(5):
    print(f"\n===== Ronde {i + 1} =====")
    hero1.attack(hero2)
    print("--- Player 1 (Alucard) ---")
    print(hero1.info)
    print("--- Player 2 (Tigreal) ---")
    print(hero2.info)
    time.sleep(1)


# ==========================================
# KESIMPULAN
# ==========================================
# - Semua atribut dibuat private (__) → tidak bisa diubah sembarangan dari luar.
# - Satu-satunya cara ubah health adalah lewat property setter → ada validasi (min 0).
# - attack() mengandung logika lengkap: hitung damage, beri EXP, cek level-up.
# - gain_level() dipanggil dari dalam attack() → enkapsulasi logika di dalam class.
# - Ini contoh nyata enkapsulasi: data tersembunyi, tapi perilaku (behavior) terkontrol.

