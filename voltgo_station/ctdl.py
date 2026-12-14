"""Cấu trúc dữ liệu tuyến tính dùng trong VoltGo Station.

LinkedQueue: FIFO, thêm cuối/lấy đầu O(1).
LinkedStack: LIFO, thêm/lấy ở đầu O(1).
Không dùng list/deque để lưu phần tử bên trong hai cấu trúc này.
"""


class Node:
    """Một nút của danh sách liên kết đơn."""
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi FIFO với head là đầu hàng và tail là cuối hàng."""
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def peek(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        node_moi = Node(value)
        if self.is_empty():
            self.head = self.tail = node_moi
        else:
            self.tail.next = node_moi
            self.tail = node_moi
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        gia_tri = self.head.value
        self.head = self.head.next
        self._size -= 1
        if self.head is None:
            self.tail = None
        return gia_tri

    def size(self):
        return self._size

    def roi_hang(self, value):
        truoc = None
        hien_tai = self.head
        while hien_tai is not None:
            if hien_tai.value == value:
                if truoc is None:
                    self.head = hien_tai.next
                else:
                    truoc.next = hien_tai.next
                if hien_tai is self.tail:
                    self.tail = truoc
                self._size -= 1
                if self._size == 0:
                    self.head = self.tail = None
                return True
            truoc = hien_tai
            hien_tai = hien_tai.next
        return False


class LinkedStack:
    """Ngăn xếp LIFO, head là đỉnh ngăn xếp."""
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def push(self, value):
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        gia_tri = self.head.value
        self.head = self.head.next
        self._size -= 1
        return gia_tri

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def size(self):
        return self._size

    def clear(self):
        self.head = None
        self._size = 0
