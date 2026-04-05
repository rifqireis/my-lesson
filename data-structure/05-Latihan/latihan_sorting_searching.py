# ==========================================
# LATIHAN: Sorting & Searching
# ==========================================
# Perbandingan 4 algoritma sorting dan 2 algoritma searching.


# ------------------------------------------
# INSERTION SORT
# ------------------------------------------
# Ambil satu elemen, geser ke posisi yang tepat di bagian yang sudah terurut.
# Seperti menyusun kartu di tangan satu per satu.

def insertion_sort(data):
    for i in range(len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and key < data[j]:  # geser elemen ke kanan sampai posisi tepat
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key                # tempatkan key di posisi yang benar
    return data


# ------------------------------------------
# BUBBLE SORT
# ------------------------------------------
# Bandingkan dua elemen bersebelahan, tukar jika salah urutan.
# Elemen terbesar "menggelembung" ke akhir setiap putaran.

def bubble_sort(data):
    for i in range(len(data)):
        for j in range(len(data) - i - 1):
            if data[j] > data[j + 1]:    # kalau kiri > kanan, tukar
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


# ------------------------------------------
# SELECTION SORT
# ------------------------------------------
# Cari elemen terkecil dari sisa data, lalu tempatkan di posisi yang benar.
# Seperti memilih kartu terkecil lalu taruh di depan satu per satu.

def selection_sort(data):
    for i in range(len(data)):
        index_terkecil = i
        for j in range(i + 1, len(data)):
            if data[j] < data[index_terkecil]:
                index_terkecil = j           # catat posisi elemen terkecil
        data[i], data[index_terkecil] = data[index_terkecil], data[i]  # tukar
    return data


# ------------------------------------------
# QUICK SORT
# ------------------------------------------
# Pilih pivot, bagi data jadi kiri (< pivot) dan kanan (> pivot), rekursif.

def quick_sort(data):
    if len(data) <= 1:
        return data

    mid = len(data) // 2 - 1
    pivot = data[mid]
    kiri  = [data[i] for i in range(len(data)) if i != mid and data[i] <  pivot]
    kanan = [data[i] for i in range(len(data)) if i != mid and data[i] >= pivot]

    return quick_sort(kiri) + [pivot] + quick_sort(kanan)


# Demo sorting
my_data = [4, 5, 2, 3, 1, 7]

print("Bubble Sort   :", bubble_sort(my_data[:]))    # pakai copy agar data asli tidak berubah
print("Insertion Sort:", insertion_sort(my_data[:]))
print("Selection Sort:", selection_sort(my_data[:]))
print("Quick Sort    :", quick_sort(my_data))


# ------------------------------------------
# LINEAR SEARCH
# ------------------------------------------
# Cari data satu per satu dari awal sampai akhir.
# Sederhana, tidak perlu data terurut. O(n).

def linear_search(data, cari):
    for i in range(len(data)):
        if data[i] == cari:
            print(f"Data ditemukan di index ke-{i}")
            return i
    return -1


# ------------------------------------------
# BINARY SEARCH
# ------------------------------------------
# Bagi array menjadi dua setiap langkah. Jauh lebih cepat, tapi WAJIB terurut. O(log n).

def binary_search(data, cari):
    awal  = 0
    akhir = len(data) - 1

    while awal <= akhir:
        mid = (awal + akhir) // 2
        if data[mid] == cari:
            return mid                   # ketemu!
        elif data[mid] < cari:
            awal = mid + 1               # cari di kanan
        else:
            akhir = mid - 1              # cari di kiri
    return -1


# Demo searching
data_terurut = [1, 2, 3, 4, 5]

hasil = binary_search(data_terurut, 5)
if hasil != -1:
    print(f"Binary Search: ditemukan di index ke-{hasil}")
else:
    print("Binary Search: data tidak ditemukan")


# ==========================================
# KESIMPULAN
# ==========================================
# SORTING (pengurutan):
# - Bubble Sort    : bandingkan bersebelahan, gelembungkan terbesar. O(n²).
# - Insertion Sort : ambil satu elemen, sisipkan ke posisi yang benar. O(n²).
# - Selection Sort : cari terkecil, letakkan di depan satu per satu. O(n²).
# - Quick Sort     : divide & conquer dengan pivot. O(n log n) rata-rata.
#
# SEARCHING (pencarian):
# - Linear Search : cek satu per satu dari awal. O(n). Tidak perlu data terurut.
# - Binary Search : bagi dua setiap langkah. O(log n). WAJIB data terurut.
#
# Pilih algoritma sesuai kebutuhan:
# - Data kecil  : Bubble/Insertion/Selection cukup & mudah dipahami.
# - Data besar  : Quick Sort lebih efisien.
# - Cari cepat  : Binary Search terbaik (asalkan data sudah terurut).

