# ==========================================
# MATERI: Singly Linked List (insert + delete_front)
# ==========================================
# Lanjutan — menambahkan operasi delete dari depan.
# Kunci optimasi: simpan referensi _tail sehingga insert_back menjadi O(1).

class Node:
    def __init__ (self, data):
        self._data = data
        self._next = None


class SinglyLinkedList:
    def __init__ (self):
        self._head = None
        self._tail = None

    def insert_front(self, data):
        # Tambah node di paling depan
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
            self._tail = new_node
            return
        new_node._next = self._head
        self._head = new_node

    def insert_back(self, data):
        # Tambah node di paling belakang — O(1) karena pakai referensi _tail
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
            self._tail = new_node
            return
        self._tail._next = new_node  # langsung sambung ke tail, tidak perlu loop!
        self._tail = new_node

    def delete_front(self):
        # Hapus node paling depan
        if self._head is None:
            return None
        if self._head == self._tail:
            # Hanya satu node tersisa → list jadi kosong
            self._head = None
            self._tail = None
        else:
            self._head = self._head._next  # geser head ke node berikutnya

    def display(self):
        if self._head is None:
            return None
        temp = self._head
        while temp:
            print(temp._data)
            temp = temp._next
        print(None)


# Demo penggunaan
new_SLL = SinglyLinkedList()

new_SLL.insert_back(1)
new_SLL.insert_front(0)
new_SLL.insert_back(2)
new_SLL.display()   # 0 → 1 → 2 → None

print("--- tambah data random ---")

new_SLL.insert_front(5)
new_SLL.insert_back(10)
new_SLL.insert_front(11)
new_SLL.insert_back(7)

# Hapus semua node dari depan satu per satu
for _ in range(9):
    new_SLL.delete_front()

new_SLL.display()  # None (list sudah kosong)


# ==========================================
# KESIMPULAN
# ==========================================
# - insert_front: node baru jadi head, _next nya menunjuk ke head lama. O(1).
# - insert_back : langsung sambung ke _tail (tanpa loop!) → O(1), bukan O(n).
#   Kuncinya: kita simpan referensi _tail, jadi tidak perlu traversal.
# - delete_front: cek dulu apakah list punya 1 node atau lebih.
#   Kalau 1 node  → set _head & _tail ke None (list kosong).
#   Kalau lebih   → cukup geser _head ke node berikutnya.
# - delete_back  : tetap O(n) karena perlu loop ke node sebelum tail.
