# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Phạm Quốc Anh
- **Lớp:** IT301A-KS25 (CNTT)
- **Link repository:** https://github.com/phamquocanha5k02/CNTT_IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Apple M2, macOS, Python 3.9.6

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue`: $O(1)$, `dequeue`: $O(1)$, `size`: $O(1)$, kiểm tra trùng khi `xe_den`: $O(n)$ | Đảm bảo vào cuối ra đầu (FIFO) trong $O(1)$ đúng ràng buộc C-02 (tự cài bằng `Node`) và dễ xoá xe giữa hàng khi rời hàng. | Python `list` bị loại vì `pop(0)` tốn $O(n)$ do dịch chuyển toàn bộ phần tử; `collections.deque` bị loại ở tầng thư viện vì vi phạm ràng buộc C-02. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | 2 `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe`: $O(1)$, `so_xe_cho`: $O(1)$ | Tách rõ hai mức ưu tiên mà vẫn giữ FIFO trong từng hàng và chống bỏ đói xe thường bằng biến đếm $O(1)$. | Một hàng đợi duy nhất kèm sắp xếp/tìm kiếm ưu tiên bị loại vì mỗi lần gọi xe tốn $O(n)$ và khó giữ luật 3 ưu tiên : 1 thường. |
| Xe rời hàng chờ (FR-07) | Duyệt tuần tự hai con trỏ (`prev`, `current`) trên `LinkedQueue` | `roi_hang`: $O(n)$ | Chỉ cần nối lại con trỏ `prev.next = current.next` và cập nhật `head`/`tail`, không phải dời mảng như `list.remove`. | `dict`/`set` kết hợp danh sách liên kết đôi (để đạt $O(1)$) bị loại vì vi phạm ràng buộc C-03 (không dùng `dict`/`set` tra cứu nhanh). |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + 2 `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear` trên stack: $O(1)$; `dat_lich`: $O(n)$ do kiểm tra trùng; `huy_lich`, `hoan_tac("huy")`, `lam_lai("huy")`: $O(n)$ | Hai ngăn xếp tự cài mô hình hoá trực tiếp cơ chế Undo/Redo theo thứ tự LIFO và xoá sạch nhánh làm lại trong $O(1)$. | Lưu toàn bộ bản sao (snapshot) của `ds_lich` sau mỗi thao tác bị loại vì tốn $O(n)$ thời gian và $O(k \cdot n)$ bộ nhớ cho $k$ thao tác. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append`: $O(1)$, đọc danh sách 5 phần tử: $O(1)$ | Khi vượt quá 5 xe, `deque(maxlen=5)` tự động đẩy xe cũ nhất ra ở đầu trái trong $O(1)$, không cần cắt thủ công. | `list` dùng `pop(0)` khi đủ 5 phần tử bị loại vì tốn thao tác dịch chuyển đầu mảng và dễ quên kiểm tra giới hạn hoặc cắt nhầm đầu. |
| Tính tiền theo bậc (FR-08) | Đệ quy tuyến tính trên danh sách tuple `bang_gia` | `tien_sac`: $O(b)$ thời gian và $O(b)$ ngăn xếp lời gọi (với $b$ là số bậc, mặc định $b = 3 \Rightarrow O(1)$) | Tổng quát cho mọi bảng giá bậc thang bất kỳ và tuân thủ hoàn toàn ràng buộc không dùng vòng lặp/comprehension/`sum`/`map`/`reduce`. | Viết cứng `if/elif` cho đúng 3 bậc bị loại vì sai khi giảng viên truyền bảng giá khác; dùng `for` bị loại vì vi phạm FR-08. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | $O(1)$ | Tạo một `Node` mới rồi gắn trực tiếp vào `self.tail.next` và cập nhật `self.tail`, `_size` không cần duyệt. |
| LinkedQueue.dequeue | $O(1)$ | Lấy `self.head.value`, dời `self.head` sang `self.head.next` (và đặt `tail = None` nếu rỗng) với số bước hằng số. |
| LinkedQueue.roi_hang | $O(n)$ | Trường hợp xấu nhất (node ở cuối hàng hoặc không tồn tại) phải duyệt qua toàn bộ $n$ node từ `head` đến `tail`. |
| LichSac.huy_lich | $O(n)$ | Phải tìm vị trí `bien_so` và gọi `ds_lich.pop(vi_tri)` dịch chuyển tối đa $n - 1$ phần tử còn lại của `list`. |
| LichSac.hoan_tac (thao tác huỷ) | $O(n)$ | Lấy thao tác từ `_lich_su` tốn $O(1)$, nhưng `ds_lich.insert(vi_tri, bien_so)` ở đầu danh sách phải dịch chuyển $n$ phần tử sang phải. |
| TramSac.xe_den | $O(n)$ | Phải duyệt cả hai hàng chờ qua `to_list()` để kiểm tra biển số trùng lặp (không dùng `dict`/`set`) trước khi `enqueue` $O(1)$. |
| TramSac.goi_xe | $O(1)$ | Chỉ kiểm tra rỗng, so sánh `_lien_tiep`, gọi một lần `dequeue()` $O(1)$ và `gan_day.append()` $O(1)$. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 22.4 | 9.0 | 0.6
40000 | 108.3 | 18.5 | 1.2
80000 | 455.9 | 37.0 | 2.4
```

Nhận xét: Khi $n$ tăng gấp đôi (`20000 -> 40000 -> 80000`), thời gian của `list.pop(0)` tăng khoảng **4,2 – 4,8 lần** (`22.4 -> 108.3 -> 455.9 ms`) vì mỗi lần `pop(0)` tốn $O(n)$ dịch mảng nên lấy hết $n$ phần tử tốn tổng $O(n^2)$. Trong khi đó, cả `LinkedQueue` (`9.0 -> 18.5 -> 37.0 ms`) và `deque` (`0.6 -> 1.2 -> 2.4 ms`) đều tăng đúng **2 lần**, phản ánh đúng độ phức tạp tổng $O(n)$ (mỗi thao tác lấy đầu $O(1)$). `deque` nhanh hơn `LinkedQueue` khoảng **15 lần** vì được cài đặt bằng C với mảng khối liên tiếp tối ưu bộ nhớ đệm CPU thay vì cấp phát từng đối tượng `Node` trong Python. Kết luận: trong sản phẩm VoltGo thực tế nên dùng `collections.deque` (hoặc `LinkedQueue` khi cần hỗ trợ thêm cấu trúc node tuỳ biến), tuyệt đối tránh `list.pop(0)` làm hàng đợi.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | $O(n)$ | Duyệt đúng 1 lần qua mọi phiên trong `ds_phien`, cộng dồn `phien["kwh"]`, không sửa đầu vào và trả `0` khi rỗng. |
| ai_bo_phien_xong | Sai | $O(n^2)$ | Mắc 3 lỗi: xoá phần tử bằng `ds_phien.remove(phien)` ngay lúc đang duyệt `for` làm bỏ sót phiên `"xong"` đứng liền nhau; làm thay đổi trực tiếp `ds_phien` đầu vào; `remove()` trong vòng lặp tốn $O(n^2)$. |
| ai_dem_luot | Đúng kết quả nhưng kém hiệu năng | $O(n^2)$ | Trả đúng danh sách `(bien_so, so_luot)` theo thứ tự xuất hiện đầu tiên, nhưng mỗi vòng lặp lại tạo list mới `[cap[0] for cap in ket_qua]` ($O(n)$), kiểm tra `not in` ($O(n)$) và gọi `ds_bien_so.count(bs)` ($O(n)$), nên cần sửa khi xử lý dữ liệu lớn. |
