# ==========================================
# MATERI: Bubble Sort
# ==========================================
# Bubble Sort adalah algoritma pengurutan yang membandingkan dua elemen bersebelahan,
# lalu menukar posisinya jika urutannya salah.
# Elemen terbesar "menggelembung" ke akhir setiap putaran.

def bubble(data):
    L = len(data)

    for i in range(L):                    # setiap putaran, 1 elemen terbesar ke posisi benar
        for j in range(0, L - 1 - i):     # -i karena elemen di akhir sudah pasti urut
            if data[j] > data[j + 1]:     # kalau kiri > kanan, tukar posisi
                data[j], data[j + 1] = data[j + 1], data[j]

    return data


my_data = [3, 1, 5, 4, 2]
sort_data = bubble(my_data)
print(sort_data)  # Output: [1, 2, 3, 4, 5]


# ==========================================
# KESIMPULAN
# ==========================================
# - Bubble Sort membandingkan dua elemen bersebelahan, lalu menukar jika salah urutan.
# - Setiap putaran luar (i), elemen TERBESAR sudah berada di posisi akhir yang benar.
# - Kompleksitas: O(n²) — lambat untuk data besar, tapi sangat mudah dipahami.
# - Kelebihan: sederhana, bagus untuk belajar konsep sorting.
# - Kekurangan: tidak efisien untuk data besar (ribuan elemen ke atas).
