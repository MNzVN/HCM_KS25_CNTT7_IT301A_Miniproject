# NHẬT KÝ SỬ DỤNG AI – VOLTGO STATION
- **Họ tên: Phan Tran Gia Khanh**
- **Lớp: CNTT7**

## 1. Bối cảnh và phạm vi

Đây là bản hoàn thiện phục vụ ôn tập. Theo xác nhận của người học, giảng viên cho phép sử dụng AI cho bài ôn này. AI được sử dụng để giải thích yêu cầu, triển khai mã, đề xuất kiểm thử, rà soát lỗi và soạn tài liệu học tập.

Các tệp được hỗ trợ:
- `ctdl.py`: cài đặt `Node`, `LinkedQueue`, `LinkedStack`.
- `lich_sac.py`: quản lý lịch sạc, hoàn tác và làm lại bằng hai ngăn xếp.
- `test_cua_toi.py`: kiểm thử cấu trúc dữ liệu và các trường hợp biên.
- `tram_sac.py`: phân loại xe và điều phối hai hàng chờ.
- `tien_sac.py`: tính tiền theo bậc bằng đệ quy.
- `do_hieu_nang.py`: đo thời gian bằng `timeit`.
- `main.py`: menu CLI và xử lý dữ liệu nhập.
- `ai_thong_ke.py`: giữ các hàm AI ban đầu và bổ sung hàm lọc đúng yêu cầu.
- `README.md`, `PHAN_TICH.md`, `HUONG_DAN_ON_TAP.md`.

## 2. Đánh giá ba hàm AI có sẵn

| Hàm | Quyết định | Nhận xét |
|---|---|---|
| `ai_tong_kwh` | Giữ | Duyệt một lượt và cộng kWh, O(n), bộ nhớ phụ O(1), với dữ liệu đầu vào đúng định dạng. |
| `ai_bo_phien_xong` | Không dùng làm bản chính | Xóa phần tử khỏi list ngay trong lúc duyệt có thể bỏ sót phần tử `xong` đứng liền nhau; đồng thời sửa list đầu vào. |
| `ai_dem_luot` | Giữ để phân tích, chưa tối ưu | Kết quả theo thứ tự xuất hiện đầu tiên nhưng nhiều lần tạo list phụ và gọi `count()`, có thể đạt O(n²). Không dùng dict/set để tra cứu nhanh vì ràng buộc cấu trúc dữ liệu của đề. |

Bản thay thế `bo_phien_xong` dùng list comprehension để tạo list mới, giữ thứ tự, không thay đổi đầu vào và chạy O(n).

## 3. Kiểm thử đã thực hiện trong môi trường tạo bản ôn

Lệnh:

```bash
python -m pytest -q
```

Kết quả tại thời điểm đóng gói: **18 passed**.

Đã kiểm tra thêm cú pháp bằng `python -m compileall -q .`.

## 4. Đo hiệu năng tham khảo

Lệnh:

```bash
python -c "from do_hieu_nang import do_goi_het; print(do_goi_het([20000, 40000, 80000]))"
```

Một lần chạy trong môi trường tạo bản ôn cho kết quả (ms):

| n | list.pop(0) | LinkedQueue | deque |
|---:|---:|---:|---:|
| 20.000 | 20.0 | 3.4 | 0.5 |
| 40.000 | 80.2 | 15.9 | 3.9 |
| 80.000 | 368.2 | 16.8 | 2.5 |

Đây là số đo của môi trường hiện tại, không phải cam kết hiệu năng trên mọi máy. Nên chạy lại nếu cần báo cáo số đo trên máy cá nhân.

## 5. Những điểm cần người học tự nắm

- Vì sao `LinkedQueue` cần cả `head`, `tail`, `_size`.
- Vì sao khi dequeue phần tử cuối phải đặt cả `head` và `tail` về `None`.
- Vì sao `roi_hang` cần xử lý riêng node đầu, node giữa và node cuối.
- Vì sao `LinkedStack` phù hợp cho undo/redo (LIFO).
- Cách lưu vị trí cũ khi hủy lịch để hoàn tác đúng thứ tự.
- Quy tắc tối đa 3 xe ưu tiên liên tiếp khi hàng thường không rỗng.
- Cách tính tiền theo từng bậc bằng đệ quy.
- Vì sao `list.pop(0)` có tổng chi phí lớn hơn dequeue của queue/deque.

## 6. Liên kết cuộc trò chuyện

Nếu cần nộp URL chia sẻ, người học tự tạo liên kết chia sẻ từ giao diện ChatGPT và bổ sung tại đây. Không tự tạo URL giả.
