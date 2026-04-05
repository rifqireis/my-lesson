# ==========================================
# MATERI: Singly Linked List (Dasar)
# ==========================================
# Linked List adalah rantai node yang saling terhubung satu arah.
# Setiap node menyimpan data + pointer ke node berikutnya (_next).
# Berbeda dari array, Linked List tidak membutuhkan memori yang berurutan.

class Node:
    def __init__(self, data):
        self._data = data   # data yang disimpan
        self._next = None   # pointer ke node berikutnya (default: kosong)


class SinglyLinkedList:
    def __init__(self):
        self._head = None  # node pertama dalam list
        self._tail = None  # node terakhir dalam list

    def add_front(self, data):
        # Tambah node baru di paling depan (head)
        new_node = Node(data)
        if self._head is None:           # list masih kosong
            self._head = new_node
            self._tail = new_node
        else:
            new_node._next = self._head  # node baru menunjuk ke head lama
            self._head = new_node        # head diperbarui ke node baru

    def add_back(self, data):
        # Tambah node baru di paling belakang (tail)
        new_node = Node(data)
        if self._head is None:           # list masih kosong
            self._head = new_node
            self._tail = new_node
        else:
            temp = self._head
            while temp._next:            # jalan sampai node terakhir
                temp = temp._next
            temp._next = new_node        # sambungkan node terakhir ke node baru
            self._tail = new_node

    def display(self):
        # Tampilkan semua isi list dari head ke tail
        temp = self._head
        while temp:
            print(temp._data)
            temp = temp._next
        print(None)  # penanda akhir list


sll = SinglyLinkedList()

sll.add_back(5)
sll.add_front(7)

sll.display()  # Output: 7 → 5 → None


# ==========================================
# KESIMPULAN
# ==========================================
# - Node = "kotak" yang berisi data + pointer _next ke node berikutnya.
# - Head = node pertama | Tail = node terakhir.
# - add_front: node baru langsung jadi head baru. O(1) (cepat).
# - add_back : harus loop ke akhir dulu lalu sambungkan. O(n) (lebih lambat).
# - Linked List cocok untuk insert/delete di berbagai posisi,
#   tapi akses data lambat karena tidak ada index langsung (harus loop).
