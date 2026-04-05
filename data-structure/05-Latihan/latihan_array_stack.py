# ==========================================
# LATIHAN: Array & Stack
# ==========================================


# ------------------------------------------
# Soal 1 - Array 1 Dimensi (Suhu Harian)
# ------------------------------------------
# Operasi dasar pada list: akses elemen, ubah nilai, append, pop.

suhu_harian = [30, 32, 31, 33, 35]

print(suhu_harian)
print(f"Suhu hari pertama: {suhu_harian[0]}, kedua: {suhu_harian[1]}, kelima: {suhu_harian[4]}")

suhu_harian[2] = 40                         # ubah elemen index ke-2
print(f"Setelah diubah      : {suhu_harian}")

suhu_harian.append(100)                     # tambah data baru di akhir
print(f"Setelah ditambah    : {suhu_harian}")

suhu_harian.pop()                           # hapus data terakhir
print(f"Setelah dihapus     : {suhu_harian}")
print(f"Jumlah data tersisa : {len(suhu_harian)}")


# ------------------------------------------
# Soal 2 - Array 2 Dimensi (Denah Parkir)
# ------------------------------------------
# List of list (2D array): akses dengan [baris][kolom], ubah nilai, tampilkan.

parkir = [
    ["P1-1", "P1-2", "P1-3"],
    ["P2-1", "P2-2", "P2-3"],
    ["P3-1", "P3-2", "P3-3"]
]

print(parkir[1][2])          # baris ke-2 (index 1), kolom ke-3 (index 2) → P2-3

parkir[0][1] = "TERISI"      # baris ke-1 kolom ke-2 terisi

for baris in parkir:
    print(baris)


# ------------------------------------------
# Soal 3 - Stack: Simulasi Lift (Naik/Turun)
# ------------------------------------------
# Gunakan Stack untuk melacak orang di dalam lift.
# N = Naik (push), T = Turun (pop).

def simulasi_lift(catatan_lift):
    stack = []

    for status in catatan_lift:
        if status == "N":
            stack.append(status)     # orang naik → masuk ke stack
            print(f"Naik  | Stack: {stack}")
        else:
            if len(stack) == 0:
                print("Sistem Error: ada yang turun tapi lift kosong!")
                break
            stack.pop()              # orang turun → keluar dari stack
            print(f"Turun | Stack: {stack}")

    if len(stack) == 0:
        print("Lift Aman: Semua orang sudah keluar.")
    else:
        print("Lift Belum Aman: Masih ada orang di dalam!")


my_lift = "NNTNNT"
simulasi_lift(my_lift)


# ------------------------------------------
# Soal 4 - Stack: Simulasi Riwayat Browser
# ------------------------------------------
# Gunakan list sebagai Stack untuk menyimulasikan tombol Back pada browser.

def simulasi_browser(alamat_website, jumlah_back):
    riwayat_browser = []

    for alamat in alamat_website:
        riwayat_browser.append(alamat)   # kunjungi halaman → push ke stack

    print(f"Riwayat awal: {riwayat_browser}")

    for i in range(jumlah_back):
        halaman_ditutup = riwayat_browser.pop()   # tekan Back → pop dari stack
        print(f"Menutup: {halaman_ditutup}")

    print(f"Halaman sekarang       : {riwayat_browser[-1]}")
    print(f"Riwayat tersisa (baru ke lama): {list(reversed(riwayat_browser))}")
    print("Simulasi selesai.")


alamatku = ["google.com", "youtube.com", "detik.com", "github.com", "instagram.com", "yahoo.com"]
simulasi_browser(alamatku, 2)


# ==========================================
# KESIMPULAN
# ==========================================
# - Array 1D : gunakan index [i] untuk akses; append() tambah akhir; pop() hapus akhir.
# - Array 2D : akses dengan [baris][kolom]; ubah nilai seperti variabel biasa.
# - Stack (LIFO):
#   * append() = push (masukkan ke atas)
#   * pop()    = pop  (keluarkan dari atas)
#   * [-1]     = peek (lihat elemen teratas)
#   * Dipakai untuk: simulasi lift, riwayat browser, undo/redo, validasi simbol.


alamatku = ["google.com", "youtube.com", "detik.com", "github.com", "instagram.com", "yahoo.com"]

print(undo(alamatku, 2))