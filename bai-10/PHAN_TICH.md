# Phân tích và thiết kế: lịch sử "Nghe gần đây"

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `record(code, title)` | `code: str`, `title: str` | Chuỗi thông báo `Đã ghi: MÃ_BÀI - TÊN_BÀI` khi là bài mới | Bẫy 1: chuẩn hóa mã bằng `strip().upper()` và tên bằng `strip()`. Bẫy 2: nếu bài đã có thì di chuyển chính node đó lên đầu, trả `Đã đưa lên đầu: ...`. Bẫy 3: nếu node đã ở đầu thì không đổi danh sách, trả `Bài MÃ_BÀI đang ở đầu lịch sử.` Bẫy 4: nếu thêm bài mới làm vượt `limit`, bỏ node ở `tail`, trả thêm phần `(bỏ bài cũ nhất: ...)`. |
| `remove_song(code)` | `code: str` | Chuỗi `Đã xóa khỏi lịch sử: MÃ_BÀI - TÊN_BÀI` | Chuẩn hóa mã bằng `strip().upper()`. Bẫy 5: không tìm thấy thì giữ nguyên danh sách và trả `Không tìm thấy bài MÃ_BÀI trong lịch sử.`; xóa node đầu, giữa, cuối hoặc node duy nhất đều phải cập nhật đúng liên kết và `head`/`tail`. |
| `to_lines()` | Không có tham số ngoài `self` | List chuỗi đánh số từ 1, duyệt `head` theo `next` (mới đến cũ) | Nếu rỗng: `["Chưa có lịch sử nghe."]`. |
| `to_lines_oldest_first()` | Không có tham số ngoài `self` | List chuỗi đánh số từ 1, duyệt `tail` theo `prev` (cũ đến mới) | Nếu rỗng: `["Chưa có lịch sử nghe."]`. |

**Quy ước chuẩn hóa:** mã bài được `strip()` rồi chuyển thành chữ hoa; tên bài được `strip()`. Giá trị lưu trong node có dạng `MÃ_BÀI - TÊN_BÀI`.

## 2. Giải pháp

### 2.1. Tách thao tác liên kết thành phương thức phụ

Dùng hai phương thức phụ để tránh lặp code:

- `_detach(node)`: gỡ một node khỏi vị trí hiện tại. Phương thức xử lý đủ bốn trường hợp: node duy nhất, node đầu, node cuối và node ở giữa. Sau khi gỡ, cập nhật `head`, `tail`, `size`; đồng thời đặt `node.prev` và `node.next` về `None`.
- `_add_to_head(node)`: đưa một node có sẵn lên đầu danh sách. Phương thức xử lý cả danh sách đang rỗng và danh sách đã có node; cập nhật `head`, `tail`, `prev`, `next`, `size`.

Nhờ vậy, `record()` khi nghe lại bài cũ chỉ cần gọi `_detach(node)` rồi `_add_to_head(node)`. Khi `record()` thêm bài mới vượt giới hạn, chỉ cần gỡ `tail` bằng `_detach(self.tail)`. `remove_song()` cũng dùng chung `_detach(node)`.

### 2.2. Bốn trường hợp gỡ node

Ký hiệu `A`, `B`, `C` là các node; `X` là node cần gỡ. Mũi tên hai chiều biểu diễn cả `next` và `prev`.

**Trường hợp 1 — Gỡ node ở đầu (danh sách có ít nhất hai node)**

Trước: `head -> X <-> B <-> C`

Sau: `head -> B <-> C`

Liên kết phải sửa:
- `head = X.next`
- `head.prev = None`
- `B` vốn là `X.next`; không cần sửa `B.next`.
- Đặt `X.prev = None`, `X.next = None`.

**Trường hợp 2 — Gỡ node ở giữa**

Trước: `A <-> X <-> C`

Sau: `A <-> C`

Liên kết phải sửa:
- `X.prev.next = X.next` (tức `A.next = C`)
- `X.next.prev = X.prev` (tức `C.prev = A`)
- Đặt `X.prev = None`, `X.next = None`.

**Trường hợp 3 — Gỡ node ở cuối (danh sách có ít nhất hai node)**

Trước: `A <-> B <-> X <- tail`

Sau: `A <-> B <- tail`

Liên kết phải sửa:
- `tail = X.prev`
- `tail.next = None`
- Đặt `X.prev = None`, `X.next = None`.

**Trường hợp 4 — Gỡ node duy nhất**

Trước: `head = tail = X`

Sau: `head = tail = None`

Liên kết phải sửa:
- `head = None`
- `tail = None`
- Đặt `X.prev = None`, `X.next = None`.

Trong cả bốn trường hợp, sau khi gỡ thành công phải giảm `size` đi 1. Cách cài đặt tổng quát là kiểm tra `node.prev` và `node.next`: nếu `prev` không tồn tại thì node đang ở đầu; nếu `next` không tồn tại thì node đang ở cuối. Khi cả hai không tồn tại, danh sách chỉ có một node.

### 2.3. Đưa node lên đầu

Nếu danh sách rỗng: đặt cả `head` và `tail` trỏ đến node; `node.prev = node.next = None`.

Nếu danh sách không rỗng:
1. `node.prev = None`.
2. `node.next = head` cũ.
3. `head.prev = node`.
4. `head = node`.
5. Tăng `size` lên 1.

## 3. Mã giả của record (đủ bốn nhánh)

```text
record(code, title):
    chuẩn hóa code = code.strip().upper()
    chuẩn hóa title = title.strip()
    tìm node có mã bài bằng code

    nếu tìm thấy node:
        nếu node chính là head:
            trả "Bài <code> đang ở đầu lịch sử."
        ngược lại:
            _detach(node)
            _add_to_head(node)
            trả "Đã đưa lên đầu: <node.value>"

    nếu không tìm thấy:
        tạo node mới có value = "<code> - <title>"
        _add_to_head(node mới)

        nếu size > limit:
            lưu giá trị tail hiện tại để đưa vào thông báo
            _detach(tail)  # loại bài cũ nhất trong O(1)
            trả "Đã ghi: <node mới> (bỏ bài cũ nhất: <bài vừa bỏ>)"

        trả "Đã ghi: <node mới>"
```

Lưu ý: tìm node theo mã cần duyệt danh sách từ `head` theo `next`. Các thao tác gỡ node, đưa node lên đầu và bỏ `tail` chỉ sửa một số liên kết nên có chi phí O(1).

## 4. Big-O thời gian (n là số bài trong lịch sử)

| Chức năng | Big-O | Lý do |
|---|---:|---|
| `record` | O(n) | Tìm bài theo mã mất O(n) trong trường hợp xấu nhất. Nếu tìm thấy hoặc cần thêm mới, các thao tác gỡ node, đưa lên đầu và bỏ `tail` đều O(1). |
| `remove_song` | O(n) | Cần duyệt để tìm mã bài, sau đó gỡ node bằng `_detach()` trong O(1). |
| `to_lines` | O(n) | Duyệt mỗi node đúng một lần từ `head` đến `tail` và tạo dòng kết quả. |
| `to_lines_oldest_first` | O(n) | Duyệt mỗi node đúng một lần từ `tail` về `head` và tạo dòng kết quả. |

**Trong `record`:**
- Bước O(n): tìm node có mã bài cần nghe lại.
- Các bước O(1): chuẩn hóa chuỗi (xét theo độ dài chuỗi đầu vào là chi phí riêng), kiểm tra node đã tìm thấy có phải `head` hay không, gỡ node bằng `_detach()`, đưa node lên đầu bằng `_add_to_head()`, tạo node mới, kiểm tra `size > limit` và gỡ `tail`.

## 5. Các bất biến cần giữ sau mọi thao tác

1. `size` luôn bằng số node thực tế trong danh sách.
2. Nếu danh sách rỗng thì `head is None` và `tail is None`.
3. Nếu danh sách không rỗng thì `head.prev is None` và `tail.next is None`.
4. Với hai node kề nhau `A` và `B`: nếu `A.next is B` thì `B.prev is A`.
5. Duyệt từ `head` theo `next` và từ `tail` theo `prev` phải gặp cùng một tập node theo hai thứ tự ngược nhau.
6. Mỗi mã bài chỉ xuất hiện tối đa một lần trong lịch sử.
7. Sau khi ghi nhận, số node không vượt quá `limit` (giả sử `limit` là số nguyên dương).
