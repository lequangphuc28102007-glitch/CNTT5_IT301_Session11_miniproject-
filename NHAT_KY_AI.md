# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Gemini | (Dán link chia sẻ cuộc trò chuyện) | Hoàn thiện `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, bản sửa `bo_phien_xong` trong `ai_thong_ke.py`, và viết `test_cua_toi.py`. |

## 2. Giữ – sửa – loại bỏ (`ai_thong_ke.py`)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | `[{"kwh": 10}, {"kwh": 25}]` -> `35`; `[]` -> `0` | Đúng yêu cầu, đơn giản, độ phức tạp O(n). |
| `ai_bo_phien_xong` | Sửa (viết lại `bo_phien_xong`) | Hai phiên `"xong"` đứng liền nhau: `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"}]` | Hàm gốc sửa trực tiếp `ds_phien` và bỏ sót phần tử `"51K-222.22"`. Bản sửa dùng list comprehension trả list mới, O(n), không sửa gốc. |
| `ai_dem_luot` | Loại bỏ (khuyến nghị viết lại bằng `dict` / `Counter`) | Danh sách 10.000 biển số khác nhau | Dù trả kết quả đúng thứ tự xuất hiện đầu tiên nhưng chạy $O(n^2)$ do gọi `count()` và dựng list tạm bên trong vòng lặp. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Đoạn lỗi phát hiện ở file khởi đầu `ctdl.py` (tự kiểm tra trước khi chạy test):**
  1. `LinkedQueue.dequeue()` thiếu dòng `self.head = self.head.next` nên không thực sự lấy node đầu ra khỏi hàng đợi, và chuỗi lỗi thiếu dấu tiếng Việt (`"hang doi rong"` thay vì `"hàng đợi rỗng"`).
  2. `LinkedQueue.roi_hang()` đặt `self._size -= 1` bên trong nhánh `if cur is self.tail:` khiến khi xoá node ở đầu hoặc giữa hàng thì `size()` không giảm.
- **Cách phát hiện & sửa:** Chạy kiểm thử biên với `roi_hang` trên phần tử đầu, giữa, cuối và kiểm tra `q.size()` sau mỗi thao tác; sau đó dời `self._size -= 1` ra ngoài `if cur is self.tail:` và bổ sung `self.head = self.head.next` trong `dequeue()`.
