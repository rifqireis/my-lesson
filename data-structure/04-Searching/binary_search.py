# ==========================================
# MATERI: Binary Search
# ==========================================
# Binary Search adalah cara mencari data dengan membagi array menjadi dua setiap langkahnya.
# SYARAT: data HARUS sudah terurut (sorted) sebelum dicari.

def binary_search(list, item):
    low = 0
    high = len(list) - 1

    while low <= high:
        mid = (low + high) // 2  # ambil index tengah
        guess = list[mid]

        if guess == item:
            return mid          # ketemu! kembalikan index-nya
        if guess > item:
            high = mid - 1      # data ada di kiri, buang bagian kanan
        else:
            low = mid + 1       # data ada di kanan, buang bagian kiri

    return None  # data tidak ditemukan


my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(binary_search(my_list, 10))  # Output: 9 (index ke-9)


# ==========================================
# KESIMPULAN
# ==========================================
# - Binary Search membagi list menjadi dua setiap langkah → sangat efisien.
# - Kompleksitas waktu: O(log n) — jauh lebih cepat dari Linear Search O(n).
# - WAJIB: data harus sudah diurutkan terlebih dahulu!
# - Kalau ketemu → kembalikan index-nya. Kalau tidak → kembalikan None.
