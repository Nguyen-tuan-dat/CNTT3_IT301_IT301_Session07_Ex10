"""Lịch sử nghe gần đây: danh sách liên kết đôi, bài vừa nghe nằm ở đầu. Mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class RecentHistory:
    def __init__(self, limit=4):
        self.head = None      # bài vừa nghe gần nhất
        self.tail = None      # bài nghe lâu nhất
        self.size = 0         # số bài trong lịch sử
        self.limit = limit    # số bài tối đa được giữ

    def _find_node(self, code):
        """Tìm node theo mã bài."""
        current = self.head
        while current is not None:
            song_code = current.value.split(" - ", 1)[0]
            if song_code == code:
                return current
            current = current.next
        return None

    def _detach(self, node):
        """Gỡ một node khỏi danh sách liên kết đôi."""

        # Nếu node có node đứng trước.
        if node.prev is not None:
            node.prev.next = node.next
        else:
            # Node đang ở đầu danh sách.
            self.head = node.next

        # Nếu node có node đứng sau.
        if node.next is not None:
            node.next.prev = node.prev
        else:
            # Node đang ở cuối danh sách.
            self.tail = node.prev

        # Tách node khỏi danh sách.
        node.prev = None
        node.next = None
        self.size -= 1

    def _add_to_head(self, node):
        """Đưa một node lên đầu danh sách."""
        node.prev = None
        node.next = self.head
        if self.head is not None:
            # Liên kết ngược từ head cũ về node mới.
            self.head.prev = node
        else:
            # Danh sách đang rỗng nên node cũng là tail.
            self.tail = node
        self.head = node
        self.size += 1
    
    def record(self, code, title):
        """Ghi nhận một lượt nghe. Trả về thông báo (xem đề, mục 2.1)."""
        # Chuẩn hóa dữ liệu đầu vào.
        code = code.strip().upper()
        title = title.strip()

        # Kiểm tra bài hát đã tồn tại chưa.
        node = self._find_node(code)
        if node is not None:
            # Bài đã ở đầu lịch sử.
            if node is self.head:
                return f"Bài {code} đang ở đầu lịch sử."

            # Gỡ node cũ rồi đưa chính node đó lên đầu.
            self._detach(node)
            self._add_to_head(node)
            return f"Đã đưa lên đầu: {node.value}"

        # Bài chưa có trong lịch sử: tạo node mới.
        new_node = Node(f"{code} - {title}")
        self._add_to_head(new_node)

        # Nếu vượt giới hạn thì bỏ bài cũ nhất.
        if self.size > self.limit:
            oldest_song = self.tail.value

            # Gỡ tail trong O(1).
            self._detach(self.tail)

            return (
                f"Đã ghi: {new_node.value} "
                f"(bỏ bài cũ nhất: {oldest_song})"
            )

        return f"Đã ghi: {new_node.value}"


    def remove_song(self, code):
        """Xóa một bài khỏi lịch sử. Trả về thông báo (xem đề, mục 2.2)."""
        # Chuẩn hóa mã bài.
        code = code.strip().upper()
        # Tìm node cần xóa.
        node = self._find_node(code)
        if node is None:
            return f"Không tìm thấy bài {code} trong lịch sử."
        song_value = node.value
        # Gỡ node, xử lý đầu/giữa/cuối/node duy nhất.
        self._detach(node)
        return f"Đã xóa khỏi lịch sử: {song_value}"


    def to_lines(self):
        """Trả về list các dòng, bài vừa nghe gần nhất đứng trước (xem đề, mục 2.3)."""
        if self.head is None:
            return ["Chưa có lịch sử nghe."]
        result = []
        current = self.head
        index = 1
        while current is not None:
            result.append(f"{index}. {current.value}")
            current = current.next
            index += 1
        return result


    def to_lines_oldest_first(self):
        """Trả về list các dòng, bài nghe lâu nhất đứng trước, đi từ tail theo prev (xem đề, mục 2.4)."""
        if self.tail is None:
            return ["Chưa có lịch sử nghe."]
        result = []
        current = self.tail
        index = 1
        while current is not None:
            result.append(f"{index}. {current.value}")
            current = current.prev
            index += 1
        return result


if __name__ == "__main__":
    history = RecentHistory(limit=4)
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("  zm002 ", " Mưa đêm "))
    print(history.record("ZM003", "Đường về nhà"))
    print(history.record("zm001", "Bình minh trên phố"))
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("ZM004", "Phố cũ"))
    print(history.record("ZM005", "Gió qua thềm"))
    for line in history.to_lines():
        print(line)
    print("Từ cũ đến mới:")
    for line in history.to_lines_oldest_first():
        print(line)
    print("Số bài trong lịch sử:", history.size)
    print(history.remove_song("ZM999"))
    print(history.remove_song("zm003"))
    print(history.remove_song("ZM005"))
    for line in history.to_lines():
        print(line)
    print("Bài cũ nhất:", history.tail.value)