# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Trợ lý AI lập trình | Phiên làm việc nội bộ IDE (chỉ áp dụng cho Phần 2 theo quy định AI-1, AI-2) | FR-05 – FR-11 (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, đánh giá và sửa `ai_thong_ke.py`) |

*(Phần 1 gồm `ctdl.py`, `lich_sac.py`, `test_cua_toi.py` được thiết kế và kiểm thử theo ràng buộc AI-0, không sử dụng `list`/`deque` trong `LinkedQueue`/`LinkedStack` và không dùng `dict`/`set`.)*

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 30, "trang_thai": "dang_sac"}]` -> trả về `60`, `ai_tong_kwh([]) -> 0` | Logic cộng dồn chính xác, không sửa `ds_phien`, độ phức tạp `O(n)`. |
| `ai_bo_phien_xong` | Sửa (thành `bo_phien_xong`) | Dùng `ds` trên có 2 phiên `"xong"` liên tiếp: `ai_bo_phien_xong` trả về sai `[51K-222.22, 51K-333.33]` (sót `51K-222.22`) và xóa mất phần tử khỏi `ds` gốc; bản sửa `bo_phien_xong` trả về `[51K-333.33]` và giữ nguyên `ds`. | Xóa trực tiếp bằng `.remove()` trong vòng lặp `for` gây lệch chỉ số (bỏ qua phần tử kế tiếp), vi phạm yêu cầu không sửa đầu vào và tốn `O(n^2)`. |
| `ai_dem_luot` | Loại bỏ (nếu dữ liệu lớn; chỉ giữ tạm khi không được dùng `dict`) | `["A", "B", "A"]` -> `[("A", 2), ("B", 1)]` (đúng với danh sách nhỏ, nhưng khi `n = 50.000` chạy rất chậm do `O(n^2)`). | Gọi `ds_bien_so.count(bs)` và dựng list `[cap[0] for cap in ket_qua]` bên trong vòng lặp khiến độ phức tạp là `O(n^2)`. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Trường hợp phát hiện và kiểm chứng biên:**
  1. **Kiểm tra dữ liệu nhập `pin_text` và `kwh_text`:** Nếu chỉ dùng `int(text)` thì chuỗi có dấu cách, số âm `"-1"`, hoặc ký tự số Unicode (`"²"`) có thể vượt qua `isdigit()` hoặc lọt điều kiện sai. Khi thử nghiệm với `pin_text = "-1"`, `"101"`, `"15.5"`, `"abc"` và `kwh_text = "0"`, `"201"`, `"-5"`, đã bổ sung kiểm tra `isascii() and isdigit()` trước khi ép `int` và kiểm tra miền `[0, 100]` / `[1, 200]`.
  2. **Chức năng 5–8 trong `main.py` với lỗi biển số:** Mục 3.2 SRS yêu cầu chức năng 5–8 in thêm `Lịch sạc: <ds>` sau thông báo, *trừ khi* báo `"Lỗi: Biển số không hợp lệ"` hoặc `"Lỗi: Xe đã có lịch sạc"`. Khi chạy thử kịch bản nhập biển số sai ở chức năng 5, 6 và đặt trùng ở chức năng 5, đã đặt dòng in `Lịch sạc:` trong nhánh hợp lệ (và nhánh `Không có lịch của xe này`) để không in thừa dòng `Lịch sạc:` khi có hai lỗi trên.
  3. **Kiểm chứng `ai_bo_phien_xong`:** Thử với hai phiên `"xong"` đứng liền nhau ở đầu danh sách đã lộ ngay lỗi bỏ sót phiên thứ hai và làm hỏng danh sách truyền vào, từ đó viết `bo_phien_xong` bằng list comprehension `O(n)`.
