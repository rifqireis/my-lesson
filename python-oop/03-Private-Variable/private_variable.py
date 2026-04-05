# ==========================================
# MATERI: Private Variable (Enkapsulasi Dasar)
# ==========================================
# Private variable adalah variabel yang TIDAK bisa diakses langsung dari luar class.
# Diberi awalan __ (dua underscore) → Python menyembunyikannya dari akses langsung.
# Untuk mengakses/mengubah, kita wajib melalui method (getter & setter).

class Hero:

    jumlah = 0  # class variable (public)

    def __init__(self, name, health):
        self.__name   = name    # private: tidak bisa diakses dengan rifqi.__name
        self.__health = health  # private: tidak bisa diakses dengan rifqi.__health

    def get_hero(self, data_name):
        # Getter: mengambil data private melalui method
        if data_name == 'name':
            return self.__name
        elif data_name == 'health':
            return self.__health
        else:
            return None

    def set_hero_name(self, new_name):
        # Setter: mengubah data private melalui method (dengan validasi)
        if new_name is not None:
            self.__name = new_name

    def attacked(self, enemy_attack):
        # Kurangi health saat diserang
        self.__health -= enemy_attack


rifqi = Hero('Rifqi', 100)

rifqi.attacked(50)
print(rifqi.get_hero('health'))  # Output: 50


# ==========================================
# KESIMPULAN
# ==========================================
# - Private variable (prefix __) mencegah akses langsung dari luar class.
# - Ini adalah konsep ENKAPSULASI: sembunyikan data, kontrol aksesnya lewat method.
# - Getter: method untuk MEMBACA data private.
# - Setter: method untuk MENGUBAH data private (bisa tambah validasi di sini).
# - Kenapa penting? Kita bisa kontrol siapa yang boleh baca/ubah data objek.



