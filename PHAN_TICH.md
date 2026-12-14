# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Nguyễn Bá Hòa
- **Lớp:** HCM_KS25_CNTT6
- **Link repository:** https://github.com/Hoaba-clouch/HCM_KS25_CNTT6_IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel(R) Core(TM) i7-9850H CPU @ 2.60GHz, Windows 10, Python 3.13.13

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue`: `O(1)`; `dequeue`: `O(1)`; kiểm tra trùng: `O(n)` | Vào ở cuối và ra ở đầu đều `O(1)`, không bị dồn mảng khi gọi xe. | `list` dùng `pop(0)` tốn `O(n)` mỗi lần gọi xe vì phải dịch toàn bộ phần tử còn lại. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe`: `O(1)` | Tách rõ hai luồng FIFO và khống chế tối đa 3 xe ưu tiên liên tiếp trong hằng số bước. | Một hàng chờ chung phải chèn/lọc theo mức pin (`O(n)` hoặc `O(log n)` không cần thiết). |
| Xe rời hàng chờ (FR-07) | Duyệt liên kết trên `LinkedQueue.roi_hang` | `roi_hang`: `O(n)` | Thao tác ít xảy ra hơn gọi xe; gỡ trực tiếp node và cập nhật `head`, `tail` mà không đổi cấu trúc hàng đợi. | Tạo mảng mới chép lại làm đổi bản chất hàng đợi liên kết và tốn thêm bộ nhớ `O(n)`. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich`: `O(n)` (kiểm tra trùng); `push`/`pop`/`clear` stack: `O(1)` | Hoàn tác/làm lại mang tính LIFO (vào sau ra trước), hai ngăn xếp giúp chuyển qua lại tức thì và `clear()` `O(1)`. | Lưu ảnh chụp (snapshot) toàn bộ `ds_lich` mỗi bước tốn `O(n)` bộ nhớ cho từng thao tác. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append`: `O(1)` | Tự động đẩy xe cũ nhất ở đầu trái khi đủ 5 xe, giữ đúng thứ tự cũ trước mới sau. | `list` với `pop(0)` tốn `O(k)` và phải tự viết logic cắt giới hạn dễ nhầm lẫn. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách các bậc `BANG_GIA` | `tien_sac`: `O(B)` (`B` là số bậc giá) | Cấu trúc bậc thang giảm dần phần kWh còn lại qua từng bậc tự nhiên theo đệ quy, độ sâu chỉ bằng số bậc. | Vòng lặp bị cấm theo đặc tả FR-08; đệ quy theo từng 1 kWh gây sâu ngăn xếp `O(kwh)`. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| `LinkedQueue.enqueue` | `O(1)` | Chỉ tạo một `Node` mới và gán trực tiếp qua con trỏ `tail` mà không duyệt danh sách. |
| `LinkedQueue.dequeue` | `O(1)` | Chỉ lấy giá trị tại `head`, dời `head = head.next` và cập nhật `tail` nếu hàng rỗng. |
| `LinkedQueue.roi_hang` | `O(n)` | Trường hợp xấu nhất phải duyệt tuần tự từ `head` đến cuối hàng để tìm hoặc xác nhận không có xe. |
| `LichSac.huy_lich` | `O(n)` | Cần tìm vị trí biển số trong `ds_lich` và `pop(vi_tri)` làm dịch chuyển các phần tử phía sau. |
| `LichSac.hoan_tac` (thao tác huỷ) | `O(n)` | Khi hoàn tác thao tác `"huy"`, phải gọi `ds_lich.insert(vi_tri, bien_so)` và dịch các phần tử sau vị trí chèn. |
| `TramSac.xe_den` | `O(n)` | Phải duyệt qua `hang_uu_tien` và `hang_thuong` để kiểm tra xe đã có trong hàng chờ hay chưa trước khi `enqueue`. |
| `TramSac.goi_xe` | `O(1)` | Chỉ kiểm tra rỗng/biến đếm `_lien_tiep`, `dequeue` từ một trong hai hàng và `append` vào `deque(maxlen=5)`. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 110.3 | 12.6 | 3.9
40000 | 559.6 | 60.9 | 29.8
80000 | 5469.8 | 66.1 | 25.2
```

Nhận xét: Khi `n` tăng gấp đôi (từ `20.000` lên `40.000`, rồi `80.000`), thời gian của `list.pop(0)` tăng vọt khoảng 5 lần rồi gần 10 lần (`110.3 ms -> 559.6 ms -> 5469.8 ms`) do tổng chi phí là `O(n^2)` vì mỗi lần lấy đầu phải dồn toàn bộ phần tử còn lại sang trái. Trong khi đó, `LinkedQueue` và `deque` chỉ tăng cỡ tuyến tính `O(n)` (`O(1)` cho mỗi lần lấy đầu) và vẫn giữ ở mức vài chục mili-giây tại `n = 80.000` (`66.1 ms` và `25.2 ms`). Vì vậy VoltGo cần dùng `LinkedQueue` (hoặc `deque`) cho hàng chờ xe thay vì `list.pop(0)`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | Đúng | `O(n)` | Duyệt qua từng phiên một lần, cộng dồn `phien["kwh"]` và không làm thay đổi `ds_phien`. |
| `ai_bo_phien_xong` | Sai | `O(n^2)` | Gọi `ds_phien.remove(phien)` trực tiếp khi đang duyệt vừa làm biến đổi danh sách đầu vào, vừa bỏ sót phần tử khi có hai phiên `"xong"` đứng liền nhau. |
| `ai_dem_luot` | Đúng chức năng nhưng chậm | `O(n^2)` | Trả đúng thứ tự xuất hiện đầu tiên nhưng tạo list comprehension `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` bên trong vòng lặp `for` nên chi phí bậc hai. |
