# ==========================================
# MATERI: Stack dan Queue
# ==========================================
# Dua struktur data yang mengatur cara memasukkan & mengambil data:
#
# Stack (Tumpukan) → LIFO: Last In, First Out
#   Bayangkan tumpukan piring. Yang terakhir ditaruh = yang pertama diambil.
#
# Queue (Antrean) → FIFO: First In, First Out
#   Bayangkan antrean kasir. Yang pertama datang = yang pertama dilayani.

class Node:
    def __init__(self, isi):
        self._isi = isi
        self._next = None


# ==========================================
# STACK (LIFO - Last In First Out)
# ==========================================
class Stack:
    def __init__(self):
        self._head = None  # top of stack (elemen paling atas)

    def push(self, isi):
        # Masukkan elemen ke atas tumpukan
        piring_baru = Node(isi)
        piring_baru._next = self._head  # node baru menunjuk ke elemen sebelumnya
        self._head = piring_baru        # head (top) diperbarui

    def pop(self):
        # Ambil dan hapus elemen paling atas
        if self._head is None:
            return None
        pegang = self._head
        self._head = self._head._next   # head digeser ke node berikutnya
        return pegang._isi

    def peek(self):
        # Lihat elemen paling atas TANPA menghapusnya
        if self._head is None:
            return None
        return self._head._isi


# ==========================================
# QUEUE (FIFO - First In First Out)
# ==========================================
class Queue:
    def __init__(self):
        self._head = None  # elemen paling depan (yang akan keluar duluan)
        self._tail = None  # elemen paling belakang (yang baru masuk)

    def enqueue(self, isi):
        # Masukkan elemen ke belakang antrean
        new_node = Node(isi)
        if self._head is None:
            self._head = new_node
            self._tail = new_node
        else:
            self._tail._next = new_node  # sambungkan ke node baru
            self._tail = new_node        # tail diperbarui

    def dequeue(self):
        # Keluarkan elemen paling depan
        if self._head is None:
            return None
        sv = self._head
        self._head = self._head._next    # head maju ke node berikutnya
        return sv._isi

    def peek(self):
        # Lihat elemen paling depan TANPA menghapusnya
        if self._head is None:
            return None
        return self._head._isi


# Demo penggunaan Queue
new_antrean = Queue()

new_antrean.enqueue(100)
print(new_antrean.peek())   # Output: 100

new_antrean.dequeue()

print(new_antrean.peek())   # Output: None (antrean sudah kosong)


# ==========================================
# KESIMPULAN
# ==========================================
# STACK (LIFO):
# - push()  → masukkan ke atas. O(1)
# - pop()   → keluarkan dari atas. O(1)
# - peek()  → lihat atas tanpa hapus. O(1)
# - Contoh nyata: tombol Ctrl+Z (undo), call stack fungsi rekursif.
#
# QUEUE (FIFO):
# - enqueue() → masukkan ke belakang. O(1)
# - dequeue() → keluarkan dari depan. O(1)
# - peek()    → lihat depan tanpa hapus. O(1)
# - Contoh nyata: antrean printer, sistem notifikasi, BFS pada graph.