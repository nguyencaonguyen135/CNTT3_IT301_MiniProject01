# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên: Nguyễn Cao Nguyên**
- **Lớp: CNTT3**
- **Link repository:**
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** AMD Ryzen 9 8940HX with Radeon Graphics, Windows 11 Home, Python 3.14.5.

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue`, mỗi queue có `head`, `tail`, `_size` | enqueue/dequeue O(1); kiểm tra xe trùng O(n) | Giữ đúng FIFO, thêm cuối và lấy đầu không dịch chuyển các phần tử khác. Hai hàng tách biệt để phân loại pin yếu. | List/deque không đáp ứng yêu cầu tự cài bằng node nối; list còn phải dịch phần tử khi lấy đầu. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` và bộ đếm ưu tiên liên tiếp | goi_xe O(1) | Bộ đếm buộc nhường một lượt cho hàng thường sau tối đa 3 xe ưu tiên liên tiếp, tránh bỏ đói xe thường. | Chỉ ưu tiên tuyệt đối có thể khiến xe thường chờ vô hạn; tìm xe có pin thấp nhất phải quét hàng và phá FIFO. |
| Xe rời hàng chờ (FR-07) | Duyệt queue và nối lại node trước/sau node bị xoá | O(n) | Xoá đúng lần xuất hiện đầu tiên và cập nhật cả `head`, `tail`, `_size`. | Chuyển queue sang list để xoá làm tăng bộ nhớ và không cần thiết. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List giữ thứ tự lịch; hai `LinkedStack` giữ thao tác | Đặt/huỷ O(n); push/pop O(1); hoàn tác/làm lại O(n) do cập nhật list | Stack phù hợp thao tác gần nhất trước; vị trí huỷ được lưu để khôi phục đúng thứ tự. | Chỉ dùng một stack không thể tách lịch sử hoàn tác và thao tác chờ làm lại. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | append O(1), đọc O(5) | Tự bỏ xe cũ nhất khi thêm xe mới, giới hạn đúng 5 phần tử. | List cần tự xoá phần tử đầu khi vượt giới hạn. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách các bậc giá | O(t), t là số bậc giá | Mỗi lời gọi tính một bậc rồi xử lý phần kWh còn lại; không cần vòng lặp. | Công thức cộng riêng từng bậc không tổng quát khi biểu giá thay đổi. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node qua `tail` và tăng bộ đếm. |
| LinkedQueue.dequeue | O(1) | Chuyển `head` sang node kế tiếp, không duyệt queue. |
| LinkedQueue.roi_hang | O(n) | Tìm node đầu tiên khớp giá trị bằng cách duyệt từ `head`. |
| LichSac.huy_lich | O(n) | Tìm biển số trong list lịch trước khi xoá. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Chèn lại biển số vào đúng vị trí trong list lịch. |
| TramSac.xe_den | O(n) | Chuẩn hoá rồi quét hai hàng để từ chối xe đã chờ; enqueue sau đó O(1). |
| TramSac.goi_xe | O(1) | Chọn queue theo bộ đếm, dequeue và ghi vào deque giới hạn. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 44.1 | 7.0 | 1.0
40000 | 159.3 | 15.0 | 2.9
80000 | 615.2 | 30.6 | 5.8

```

Kết quả là một lần đo bằng `timeit(number=1)` trên máy ghi ở đầu tài liệu. Khi n tăng gấp đôi, `list.pop(0)` tăng khoảng 3.6–3.9 lần, phù hợp với độ phức tạp gần O(n²) do phải dồn phần tử sau mỗi lần lấy. `LinkedQueue` tăng khoảng 2.0–2.1 lần, còn deque ở mốc đầu tăng 2.9 lần và ở mốc sau tăng 2 lần; sai số tương đối lớn ở thời gian ngắn là bình thường khi chỉ đo một lần. Với ứng dụng cần tự cài cấu trúc dữ liệu, dùng `LinkedQueue`; nếu không có ràng buộc tự cài, deque có hiệu năng lấy đầu tốt nhất trong phép đo này.

(Viết 3-5 câu – xoá dòng này)

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng với dữ liệu phiên hợp lệ; O(n) | Duyệt mỗi phiên đúng một lần và cộng kWh. |
| ai_bo_phien_xong | Sai yêu cầu; O(n²) xấu nhất | `remove` ngay trong lúc duyệt làm thay đổi đầu vào và có thể bỏ qua phiên "xong" đứng cạnh nhau. |
| ai_dem_luot | Đúng về kết quả; O(n²) | Giữ thứ tự xuất hiện đầu tiên, nhưng mỗi phần tử tạo danh sách kiểm tra và gọi `count`; không dùng dict/set do ràng buộc C-03. |
