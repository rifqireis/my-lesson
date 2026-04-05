# ==========================================
# MATERI: Linked List dalam OOP
# ==========================================
# Implementasi Linked List menggunakan konsep OOP dengan private variable.
# Node dan LinkedList sama seperti sebelumnya, tapi atribut dibuat private (__).

class Node:
    def __init__(self, data):
        self.__data = data   # data private
        self.__next = None   # pointer private ke node berikutnya


class LinkedList:
    def __init__(self):
        self.__head = None  # head private

    def add(self, isi):
        # Tambah node baru di depan (add_front)
        new_node = Node(isi)
        if self.__head is None:
            self.__head = new_node
        else:
            # NOTE: karena __next adalah private, tidak bisa diakses dari luar Node.
            # Untuk akses cross-object private variable di Python, perlu method getter/setter.
            # Di sini masih dalam tahap eksplorasi / draft.
            new_node.__next = self.__head
            self.__head = new_node


# ==========================================
# KESIMPULAN
# ==========================================
# - Private variable (prefix __) mencegah akses dari luar class.
# - Tantangan Linked List dengan private variable:
#   Node.__next tidak bisa diakses langsung dari LinkedList karena beda class.
#   Solusinya: buat method getter/setter di Node, atau gunakan prefix _ (protected)
#   alih-alih __ (private) agar subclass/class lain masih bisa mengaksesnya.
# - Lihat implementasi lengkap di folder 02-Linked-LIst/ yang menggunakan _next (protected).