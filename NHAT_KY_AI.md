# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Gemini) | Phiên làm việc cục bộ trên máy cá nhân (CLI) | Hỗ trợ triển khai & kiểm chứng Phần 2: `tram_sac.py` (FR-05–FR-07), `tien_sac.py` (FR-08), `do_hieu_nang.py` (FR-09), `main.py` (FR-10), `ai_thong_ke.py` (FR-11) |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 25, "trang_thai": "dang_sac"}]` → `35`; `ds = []` → `0` | Logic đúng hoàn toàn với yêu cầu, độ phức tạp $O(n)$, xử lý tốt danh sách rỗng và không gây tác dụng phụ lên đầu vào. |
| ai_bo_phien_xong | Loại bỏ (thay bằng `bo_phien_xong`) | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"}]` → `ai_bo_phien_xong(ds)` trả về **2 phần tử** (bỏ sót `"51K-222.22"` có `trang_thai == "xong"`) và làm biến đổi trực tiếp `ds` gốc | Vừa sai logic khi có 2 phiên `"xong"` kề nhau (do xoá phần tử trong khi lặp `for`), vừa vi phạm yêu cầu không sửa `ds_phien`, vừa có độ phức tạp $O(n^2)$ vì gọi `remove()` trong vòng lặp. Thay bằng list comprehension `[p for p in ds_phien if p["trang_thai"] != "xong"]` đạt $O(n)$ và giữ nguyên đầu vào. |
| ai_dem_luot | Sửa | `ds = ["51K-111.11", "30A-222.22", "51K-111.11"]` → `[("51K-111.11", 2), ("30A-222.22", 1)]` (đúng kết quả nhưng với `n = 20.000` phần tử khác nhau chạy chậm theo bậc $O(n^2)$) | Kết quả đúng và giữ đúng thứ tự xuất hiện đầu tiên, nhưng cài đặt hiện tại tốn $O(n^2)$ do tạo list tạm `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` lặp đi lặp lại trong vòng lặp. Khi tối ưu cho báo cáo lớn nên đếm một lượt bằng bảng băm ($O(n)$) hoặc tránh tạo list phụ lặp lại. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Trong quá trình kiểm chứng các trường hợp biên cho Phần 2, đã rà soát và phát hiện một lỗi tiềm ẩn ở bước kiểm tra đầu vào `pin_text` trong `TramSac.xe_den` (FR-05):
- **Vấn đề:** Nếu chỉ kiểm tra `int(pin_text)` trực tiếp mà không chặn kiểu `bool` (`True`/`False`) hoặc số thực (`float` như `15.5`), thì trong Python `int(True) == 1`, `int(False) == 0`, và `int(15.5) == 15` đều không ném `ValueError`, khiến dữ liệu không phải số nguyên vẫn lọt qua.
- **Dữ liệu thử làm lộ lỗi:** `tram.xe_den("51K-999.99", True)`, `tram.xe_den("51K-999.99", 15.5)`, `tram.xe_den("51K-999.99", "15.0")`, `tram.xe_den("51K-999.99", "-1")`, `tram.xe_den("51K-999.99", "101")`.
- **Cách sửa & kiểm chứng:** Bổ sung điều kiện `if isinstance(pin_text, bool) or not isinstance(pin_text, (int, str)): raise ValueError("Pin phải là số nguyên từ 0 đến 100")` trước khi ép `int(pin_text.strip())` và kiểm tra `0 <= pin <= 100`. Ngoài ra còn kiểm chứng thêm các biên quan trọng khác:
  - FR-06: 5 xe ưu tiên + 2 xe thường ra đúng thứ tự `U1, U2, U3, T1, U4, U5, T2`; chỉ có 4 xe ưu tiên khi hàng thường rỗng vẫn gọi đủ 4 xe không trả `None`.
  - FR-08: Kiểm tra bằng AST để chắc chắn `tien_sac.py` hoàn toàn không chứa `for`, `while`, comprehension, `sum`, `map`, `reduce` và chạy đúng với bảng giá tuỳ biến `[(5, 1000), (None, 2000)]`.
  - FR-10: Chạy kịch bản menu dài với đầy đủ lỗi nhập liệu (biển số sai, pin sai, kWh `0`/`201`/`abc`, chọn menu `11`/`xyz`, hoàn tác/làm lại lúc rỗng, huỷ xe không có vẫn in `Lịch sạc:` còn đặt trùng/biển số sai thì không in `Lịch sạc:`).
