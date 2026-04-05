# ==========================================
# MATERI: Doubly Linked List
# ==========================================
# Doubly Linked List (DLL) adalah Linked List di mana setiap node punya dua pointer:
#   - _next : menunjuk ke node BERIKUTNYA
#   - _prev : menunjuk ke node SEBELUMNYA
# Ini memungkinkan traversal maju DAN mundur, serta delete lebih mudah.

class Node:
    def __init__(self, data):
        self._data = data
        self._next = None  # pointer ke node berikutnya
        self._prev = None  # pointer ke node sebelumnya


class DLL:
    def __init__(self):
        self._head = None  # node pertama
        self._tail = None  # node terakhir

    def insert_front(self, data):
        # Tambah node di paling depan
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
            self._tail = new_node
        else:
            new_node._next = self._head      # node baru → head lama
            self._head._prev = new_node      # head lama ← node baru
            self._head = new_node            # head diperbarui

    def insert_mid(self, data, index):
        # Tambah node setelah index tertentu (1-based)
        new_node = Node(data)
        if self._head is None:
            return None
        temp = self._head
        if index < 1:
            return None
        for i in range(1, index):
            temp = temp._next
        after = temp._next
        if after is not None:
            after._prev = new_node       # node sesudah ← node baru
        new_node._next = temp._next      # node baru → node sesudah
        temp._next = new_node            # node sebelum → node baru
        new_node._prev = temp            # node baru ← node sebelum

    def insert_back(self, data):
        # Tambah node di paling belakang
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
            self._tail = new_node
        else:
            new_node._prev = self._tail      # node baru ← tail lama
            self._tail._next = new_node      # tail lama → node baru
            self._tail = new_node            # tail diperbarui

    def display(self):
        if self._head is None:
            return None
        temp = self._head
        while temp:
            print(temp._data)
            temp = temp._next
        print(None)

    def delete(self, index):
        # Hapus node di index tertentu (0-based)
        if self._head is None:
            return None
        target = self._head
        for i in range(0, index):
            if target._next is None:
                return None           # index melebihi panjang list
            target = target._next
        before = target._prev
        after = target._next

        if target._prev is None:
            # Hapus node pertama (head)
            self._head = target._next
            if self._head is not None:
                self._head._prev = None
            return

        if target._next is not None:
            # Hapus node di tengah
            after._prev = target._prev
            before._next = target._next
        else:
            # Hapus node terakhir (tail)
            self._tail = target._prev
            before._next = None


# Demo penggunaan
doubly = DLL()

doubly.insert_front(2)
doubly.display()         # 2 → None
print("")

doubly.insert_front(1)
doubly.display()         # 1 → 2 → None
print("")

doubly.insert_back(4)
doubly.display()         # 1 → 2 → 4 → None
print("")

doubly.insert_mid(3, 2)
doubly.display()         # 1 → 2 → 3 → 4 → None

doubly.delete(3)
doubly.display()         # 1 → 2 → 3 → None


# ==========================================
# KESIMPULAN
# ==========================================
# - Doubly Linked List punya DUA pointer per node: _next (maju) dan _prev (mundur).
# - insert_front : O(1) — langsung update head.
# - insert_back  : O(1) — langsung update tail (karena kita simpan referensi _tail).
# - insert_mid   : O(n) — harus loop sampai posisi yang diinginkan.
# - delete       : O(n) — harus loop untuk menemukan node target.
# - Keunggulan vs Singly: bisa traversal dua arah, delete lebih mudah (punya _prev).
# - Kekurangan: butuh memori lebih banyak karena setiap node punya 2 pointer.
