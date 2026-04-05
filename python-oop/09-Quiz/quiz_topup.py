# ==========================================
# QUIZ: Inheritance + Enkapsulasi
# ==========================================
# Studi kasus: Sistem Top-Up (game & pulsa).
# Parent class: Transaksi (data umum).
# Child class : TopUpGame, TopUpPulsa (data spesifik masing-masing).
# Menggunakan super() untuk memanggil __init__ parent.
# Menggunakan __str__ untuk format output yang rapi.

class Transaksi:
    def __init__(self, ID, date, qty, status):
        self._ID     = ID      # protected: bisa diakses child class
        self._date   = date
        self._qty    = qty
        self._status = status


class TopUpGame(Transaksi):
    def __init__(self, ID, date, qty, status, user_ID, server_ID, game_name):
        super().__init__(ID, date, qty, status)  # panggil __init__ parent
        self.__user_ID   = user_ID    # private: khusus TopUpGame
        self.__server_ID = server_ID
        self.__game_name = game_name

    def __str__(self):
        # __str__ dipanggil saat kita print(objek) → format struk pembelian
        return f"""
        =================================
             STRUK PEMBELIAN GAME
        =================================
        ID Transaksi : {self._ID}
        Tanggal      : {self._date}
        Status       : {self._status}
        ---------------------------------
        Game         : {self.__game_name}
        User ID      : {self.__user_ID}
        Server ID    : {self.__server_ID}
        Item/Qty     : {self._qty}
        =================================
        """


class TopUpPulsa(Transaksi):
    def __init__(self, ID, date, qty, status, phone_number, provider):
        super().__init__(ID, date, qty, status)
        self.__phone_number = phone_number
        self.__provider     = provider


# Buat transaksi baru
new_transaksi = TopUpGame(
    input("Masukkan nomor transaksi : "),
    input("Masukkan tanggal transaksi: "),
    3, "success",
    797533444, 12172, "Mobile Legends"
)

print(new_transaksi)  # memanggil __str__ secara otomatis


# ==========================================
# KESIMPULAN
# ==========================================
# - Inheritance: TopUpGame dan TopUpPulsa mewarisi atribut dari Transaksi (ID, date, dsb).
# - super().__init__(): cara memanggil constructor parent di dalam constructor child.
# - Protected (_) vs Private (__):
#   * _atribut  : bisa diakses oleh class turunan (child).
#   * __atribut : hanya bisa diakses di dalam class yang mendefinisikannya.
# - __str__: method spesial yang menentukan tampilan saat objek di-print().
#   Sangat berguna untuk membuat format output yang rapi dan mudah dibaca.