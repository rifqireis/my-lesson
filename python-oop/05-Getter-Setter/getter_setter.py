# ==========================================
# MATERI: Getter & Setter dengan @property
# ==========================================
# Python menyediakan decorator @property untuk membuat getter/setter yang lebih rapi.
# Dengan @property, kita bisa akses method seolah-olah seperti atribut (tanpa kurung ()).
#
# Pola:
# @property          → getter (baca nilai)
# @nama.setter       → setter (ubah nilai)
# @nama.getter       → getter eksplisit (jarang dipakai, biasanya cukup @property)

class Hero:

    def __init__(self, name, health, armor):
        self.__name   = name
        self.__health = health
        self.__armor  = armor

    @property
    def info(self):
        # Getter: tampilkan info hero sebagai string
        return f"name\t: {self.__name} \nhealth\t: {self.__health} \narmor\t: {self.__armor}"

    @property
    def armor(self):
        # Getter untuk armor
        return self.__armor

    @armor.setter
    def armor(self, input):
        # Setter untuk armor: ubah nilai armor dari luar
        self.__armor = input


rifqi = Hero('Rifqi', 100, 10)

print(rifqi.info)        # akses seperti atribut, bukan metode ()

rifqi.armor = 25         # setter: ubah armor
print(rifqi.armor)       # getter: baca armor baru → Output: 25


# ==========================================
# KESIMPULAN
# ==========================================
# - @property membuat method bisa dipanggil tanpa kurung: rifqi.info (bukan rifqi.info()).
# - @property (getter): untuk MEMBACA nilai private.
# - @nama.setter      : untuk MENGUBAH nilai private.
# - Manfaat: kita bisa menambahkan validasi di setter (misal: armor tidak boleh negatif).
# - Ini adalah cara Python yang "bersih" untuk enkapsulasi dibanding getter/setter manual.

