"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng ô tô chờ sửa của gara AutoFix.

Ô tô đến trước được sửa trước. Mỗi phần tử trong hàng là mã phiếu sửa (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (ô tô sắp được sửa)
        self.tail = None    # node cuối hàng (ô tô vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        if self.head is None:
            raise IndexError("Hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return self._size

    def roi_hang(self, value):
        if self.head is None:
            return False

        # Trường hợp node cần xóa nằm ở đầu hàng
        if self.head.value == value:
            self.head = self.head.next
            if self.head is None:  # Nếu hàng chỉ có 1 phần tử duy nhất
                self.tail = None
            self._size -= 1
            return True

        # Trường hợp node cần xóa nằm ở giữa hoặc cuối hàng
        prev = self.head
        curr = self.head.next
        while curr is not None:
            if curr.value == value:
                prev.next = curr.next
                if curr == self.tail:  # Nếu node bị xóa nằm ở cuối hàng
                    self.tail = prev
                self._size -= 1
                return True
            prev = curr
            curr = curr.next

        return False
    