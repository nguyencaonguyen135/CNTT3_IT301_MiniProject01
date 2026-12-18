# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Copilot trong VS Code | Chưa tạo link chia sẻ công khai; bổ sung link từ nền tảng trước khi nộp nếu giảng viên yêu cầu | Hoàn thiện và kiểm thử phần 2; phân tích ba hàm `ai_*` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"kwh": 10}, {"kwh": 20}]` cho tổng `30`; danh sách rỗng cho `0` | Đúng yêu cầu với dữ liệu phiên hợp lệ, duyệt tuyến tính O(n), không sửa dữ liệu. |
| ai_bo_phien_xong | Sửa | Hai phiên liên tiếp có `trang_thai="xong"` theo sau bởi phiên đang sạc | Xoá phần tử khỏi list trong lúc duyệt vừa sửa đầu vào vừa có thể bỏ sót phần tử kế tiếp. Bản thay thế `bo_phien_xong` tạo list mới, giữ thứ tự và chạy O(n). |
| ai_dem_luot | Giữ | `["A", "B", "A"]` cho `[("A", 2), ("B", 1)]`; danh sách rỗng cho `[]` | Kết quả giữ đúng thứ tự xuất hiện đầu tiên. Độ phức tạp O(n²); với ràng buộc không tra cứu bằng dict/set, có thể chấp nhận cho dữ liệu báo cáo nhỏ. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Hàm `ai_bo_phien_xong` gọi `ds_phien.remove(phien)` ngay trong vòng `for phien in ds_phien`. Với hai phiên `"xong"` liên tiếp, sau khi xoá phiên đầu, phiên kế tiếp dịch vào vị trí vừa duyệt nhưng iterator chuyển sang vị trí tiếp theo; phiên `"xong"` thứ hai bị giữ lại. Lệnh `remove` còn làm thay đổi list đầu vào. Đã kiểm chứng với dữ liệu gồm hai phiên xong liên tiếp và một phiên đang sạc; bản `bo_phien_xong` dùng lọc tạo list mới để không bỏ sót và không sửa input.
