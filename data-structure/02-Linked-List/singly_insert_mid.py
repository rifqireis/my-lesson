# ==========================================
# MATERI: Singly Linked List (add_front, add_back, add_mid)
# ==========================================
# Lanjutan dari singly_dasar.py — menambahkan operasi insert di tengah.

class Node:
    def __init__(self, data):
        self._data = data   # data yang disimpan
        self._next = None   # pointer ke node berikutnya


class LinkedList:
    def __init__(self):
        self._head = None  # awalnya list kosong

    def add_front(self, data):
        # Tambah node di paling depan
        new_node = Node(data)
        temp = self._head
        if temp is not None:
            new_node._next = temp    # node baru menunjuk ke head lama
            self._head = new_node
        else:
            self._head = new_node    # list kosong → langsung jadi head

    def add_back(self, data):
        # Tambah node di paling belakang
        new_node = Node(data)
        temp = self._head
        if temp is not None:
            while temp._next is not None:  # jalan sampai node terakhir
                temp = temp._next
            temp._next = new_node          # sambungkan ke node baru
        else:
            self._head = new_node          # list kosong → langsung jadi head

    def add_mid(self, data, position):
        # Tambah node di posisi tertentu (1-based: posisi 1 = setelah node pertama)
        new_node = Node(data)
        temp = self._head
        for i in range(1, position):
            if temp is None:
                return              # posisi melebihi panjang list
            temp = temp._next
        new_node._next = temp._next  # node baru → node sesudahnya
        temp._next = new_node        # node sebelumnya → node baru

    def display(self):
        temp = self._head
        while temp is not None:
            print(temp._data)
            temp = temp._next
        print(None)


LL = LinkedList()

LL.add_front(20)
LL.add_back(30)
LL.add_mid(100, 2)   # sisipkan 100 setelah posisi ke-2

LL.display()  # Output: 20 → 30 → 100 → None


# ==========================================
# KESIMPULAN
# ==========================================
# - add_front: node baru langsung jadi head. O(1).
# - add_back : harus loop sampai akhir baru disambungkan. O(n).
# - add_mid  : loop sampai posisi yang diinginkan, lalu sisipkan node baru. O(n).
# - Perbedaan dengan array: Linked List tidak punya index langsung,
#   tapi insert di tengah lebih efisien karena tidak perlu geser semua elemen.
