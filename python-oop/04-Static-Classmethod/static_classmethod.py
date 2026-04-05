# ==========================================
# MATERI: @staticmethod dan @classmethod
# ==========================================
# Dua jenis method "khusus" yang tidak butuh objek untuk dipanggil.
#
# @staticmethod : tidak menerima self atau cls → seperti fungsi biasa di dalam class.
#                 Harus sebutkan nama class-nya secara eksplisit.
#
# @classmethod  : menerima cls (referensi ke class itu sendiri) → otomatis mendeteksi
#                 class pemanggilnya. Cocok untuk dipanggil oleh subclass.

class Hero:

    __jumlah = 0  # private class variable

    def __init__(self, name):
        self.__name = name
        Hero.__jumlah += 1

    @staticmethod
    def get_jumlah_static():
        # Harus tulis Hero.__jumlah eksplisit → tidak fleksibel untuk subclass
        return Hero.__jumlah

    @classmethod
    def get_jumlah(cls):
        # cls otomatis merujuk ke class pemanggil → fleksibel untuk subclass
        return cls.__jumlah


rifqi = Hero('Rifqi')
zora  = Hero('Zora')
mario = Hero('Mario')

print(Hero.get_jumlah())       # Output: 3


class Turret:
    __jumlah = 0

    def __init__(self, name):
        self.name = name
        Turret.__jumlah += 1

    @classmethod
    def get_jumlah(cls):
        return cls.__jumlah


blue_turret = Turret('Blue Turret')
red_turret  = Turret('Red Turret')

print(Turret.get_jumlah())     # Output: 2


# ==========================================
# KESIMPULAN
# ==========================================
# - @staticmethod: tidak punya akses ke class (cls) maupun objek (self).
#   Harus tulis nama class secara manual. Cocok untuk fungsi utilitas sederhana.
#
# - @classmethod : punya akses ke class lewat parameter cls.
#   Otomatis mendeteksi class pemanggilnya → lebih fleksibel, terutama saat
#   dipakai dengan inheritance (subclass bisa mewarisi dan menggunakannya).