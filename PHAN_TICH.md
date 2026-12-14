# PHÂN TÍCH – VOLTGO STATION

Tài liệu bám theo SRS VOLTGO STATION v1.0. Các số đo FR-09 phải được chạy trên máy của sinh viên; không điền số liệu ước đoán.

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc | Big-O chính | Lý do / phương án không chọn |
|---|---|---|---|
| Hàng chờ xe ưu tiên và thường | Hai `LinkedQueue` | enqueue, dequeue, peek, size: O(1); tìm và rời xe: O(n) | Node liên kết giữ FIFO và thêm/lấy đầu-cuối ổn định. Không dùng list vì `pop(0)` phải dịch chuyển phần tử, O(n). |
| Lịch sạc trong ngày | `list` | Thêm cuối O(1) khấu hao; tìm/xóa O(n) | Cần giữ thứ tự lịch và lưu vị trí để hoàn tác thao tác hủy. Không cần cấu trúc tra cứu nhanh; SRS cấm dict/set làm công cụ tra cứu nhanh. |
| Lịch sử hoàn tác/làm lại | Hai `LinkedStack` | push, pop, peek, size, clear: O(1) | Ngăn xếp phù hợp LIFO: thao tác gần nhất được hoàn tác trước, thao tác vừa hoàn tác được làm lại trước. |
| Năm xe vừa gọi gần nhất | `collections.deque(maxlen=5)` | Thêm cuối O(1) | Tự loại xe cũ nhất khi vượt giới hạn; không cần tự dịch chuyển list. |
| Bảng giá theo bậc | Danh sách các cặp (giới hạn, đơn giá) và đệ quy | O(b), b là số bậc giá | Mỗi lời gọi xử lý một bậc, đúng yêu cầu đệ quy; không dùng vòng lặp/comprehension/sum/map/reduce trong hàm tính tiền. |
| Đo hiệu năng | `timeit` và list/LinkedQueue/deque | list.pop(0) tổng O(n²); lấy hết queue/deque O(n) | So sánh cùng thao tác lấy phần tử đầu; chuẩn bị dữ liệu trước khi bấm giờ. |

## 2. Big-O các phương thức chính

### LinkedQueue (Nhóm A – sinh viên tự triển khai)
- `enqueue`: O(1), nối node mới vào `tail`; cập nhật `head` khi hàng đang rỗng.
- `dequeue`: O(1), lấy `head`; nếu lấy node cuối thì phải đặt cả `head` và `tail` về `None`.
- `size`: O(1), trả bộ đếm `_size`.
- `roi_hang`: O(n), duyệt tìm node đầu tiên có giá trị cần xóa; cập nhật liên kết, `head`, `tail`, `_size` tương ứng.

### LinkedStack và LichSac (Nhóm A – sinh viên tự triển khai)
- `push`, `pop`, `peek`, `size`, `clear`: O(1) theo thiết kế ngăn xếp liên kết.
- `dat_lich`: kiểm tra trùng O(n), thêm cuối list O(1) khấu hao, tổng O(n).
- `huy_lich`: tìm và xóa phần tử trong list O(n).
- `hoan_tac`, `lam_lai`: thao tác stack O(1); khôi phục/xóa trong `ds_lich` có thể O(n).

### Nhóm B
- `xe_den`: chuẩn hóa/kiểm tra biển số O(1); kiểm tra trùng bằng duyệt hai hàng O(n); enqueue O(1), tổng O(n).
- `goi_xe`: dequeue O(1), cập nhật deque giới hạn 5 phần tử O(1).
- `roi_hang`: tìm trong hai hàng O(n).
- `tien_sac`: O(b) lời gọi đệ quy với b bậc giá; bảng giá mặc định có 3 bậc.
- `bo_phien_xong`: O(n), duyệt một lần và tạo list kết quả mới.

## 3. Phân tích ba hàm AI có sẵn

### `ai_tong_kwh(ds_phien)` – GIỮ
Duyệt một lần, cộng trường `kwh` của từng phiên. Độ phức tạp O(n), bộ nhớ phụ O(1). Đúng yêu cầu khi mỗi phần tử có khóa `kwh` hợp lệ.

### `ai_bo_phien_xong(ds_phien)` – LOẠI BỎ / THAY BẰNG BẢN SỬA
Hàm gọi `remove()` trên chính list đang được duyệt. Khi hai phiên đã xong nằm cạnh nhau, phần tử kế tiếp bị dịch sang vị trí hiện tại nhưng vòng lặp chuyển sang chỉ số tiếp theo, vì vậy có thể bỏ sót phiên cần xóa. Hàm cũng sửa trực tiếp list đầu vào, trái yêu cầu không làm thay đổi dữ liệu gốc. Bản `bo_phien_xong` mới tạo list kết quả bằng một lượt lọc, giữ thứ tự, không sửa list đầu vào và có độ phức tạp O(n).

Dữ liệu phản biện tối thiểu:
- `xong, xong, dang_sac`: hàm cũ có thể giữ sót phiên `xong` thứ hai; bản mới chỉ trả `dang_sac`.
- `dang_sac, xong, xong`: kiểm tra trường hợp các phiên đã xong ở cuối danh sách.
- Danh sách rỗng: kết quả phải là list rỗng.
- Lưu bản sao đầu vào trước khi gọi: xác nhận hàm mới không thay đổi dữ liệu gốc.

### `ai_dem_luot(ds_bien_so)` – SỬA/THAY THẾ NẾU CẦN MỞ RỘNG
Hàm hiện tại cho kết quả đúng theo thứ tự xuất hiện đầu tiên với dữ liệu biển số thông thường, nhưng mỗi lượt lặp lại tạo list biển số đã đếm và gọi `count()` quét toàn bộ dữ liệu. Độ phức tạp tổng thể O(n²). Không phù hợp khi số lượt tăng lớn. Nếu tối ưu, có thể dùng cách đếm tuyến tính nhưng phải tôn trọng ràng buộc C-03 của SRS: không dùng dict/set làm công cụ tra cứu nhanh. Vì vậy cần cân nhắc một cấu trúc phù hợp với giới hạn môn học thay vì tự ý dùng dict/set.

## 4. FR-09 – Bảng đo hiệu năng trên máy sinh viên

Chạy trong thư mục `voltgo_station`:

```bash
python -c "from do_hieu_nang import do_goi_het; print(do_goi_het([20000, 40000, 80000]))"
```

Ghi nguyên số đo thực tế từ máy chạy vào bảng dưới đây (đơn vị ms):

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20.000 | **Điền số đo** | **Điền số đo** | **Điền số đo** |
| 40.000 | **Điền số đo** | **Điền số đo** | **Điền số đo** |
| 80.000 | **Điền số đo** | **Điền số đo** | **Điền số đo** |

Nhận xét sau khi đo: khi n tăng gấp đôi, `list.pop(0)` thường tăng thời gian nhanh hơn đáng kể do phải dồn các phần tử còn lại sau mỗi lần lấy (tổng O(n²)). LinkedQueue và deque lấy đầu trong O(1), nên tổng thời gian tăng gần tuyến tính O(n). Kết quả thực tế còn phụ thuộc cấu hình máy, phiên bản Python và tải hệ thống.

## 5. Checklist trước khi nộp
- [ ] Tự hoàn thiện `ctdl.py`, `lich_sac.py`, `test_cua_toi.py` theo quy định AI-0.
- [ ] Chạy `python -m pytest -q` trong `voltgo_station` và bảo đảm tất cả test xanh.
- [ ] Thay ba dòng “Điền số đo” bằng kết quả FR-09 thật trên máy của mình.
- [ ] Đọc và giải thích được mã nguồn, đặc biệt là các trường hợp biên của Nhóm A.
