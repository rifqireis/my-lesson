# ==========================================
# MATERI: Quick Sort
# ==========================================
# Quick Sort menggunakan strategi "divide and conquer":
# Pilih satu elemen sebagai pivot, lalu bagi data menjadi:
#   - kiri   : elemen < pivot
#   - tengah : elemen == pivot
#   - kanan  : elemen > pivot
# Ulangi secara rekursif sampai semua bagian terurut.

def quick_sort(arr):
    if len(arr) <= 1:
        return arr  # base case: 0 atau 1 elemen sudah pasti urut

    pivot = arr[len(arr) // 2]  # pilih elemen tengah sebagai pivot

    left   = [x for x in arr if x < pivot]   # elemen lebih kecil dari pivot
    middle = [x for x in arr if x == pivot]  # elemen sama dengan pivot
    right  = [x for x in arr if x > pivot]   # elemen lebih besar dari pivot

    return quick_sort(left) + middle + quick_sort(right)  # gabungkan hasil rekursif


my_arr = [3, 4, 8, 2, 10, 5, 1, 9, 6, 7]
print(quick_sort(my_arr))  # Output: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# ==========================================
# KESIMPULAN
# ==========================================
# - Quick Sort memilih pivot lalu membagi data menjadi tiga bagian: kiri, tengah, kanan.
# - Rekursi terus berjalan sampai setiap bagian hanya punya 1 elemen (sudah terurut).
# - Kompleksitas rata-rata: O(n log n) — sangat efisien untuk data besar.
# - List comprehension ([x for x in arr if ...]) membuat kode lebih ringkas & Pythonic.
# - Bedanya dengan Bubble Sort: Quick Sort jauh lebih cepat di data besar.