# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Lê Quang Phúc
- **Lớp:** (Điền tên lớp) – MSSV: N25DTCN107
- **Link repository:** (Dán link GitHub repository `[Tên Lớp]_IT301_MiniProject01`)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Linux (x86_64), Python 3.10.16

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`) | `enqueue` O(1), `dequeue` O(1), `size` O(1) | Đảm bảo FIFO tuyệt đối với thời gian O(1) ở cả hai đầu, tự cài đặt theo yêu cầu Phần 1. | `list` của Python vì `list.pop(0)` tốn O(n) do phải dịch chuyển toàn bộ phần tử còn lại. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` riêng (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe` O(1) | Tách bạch hai luồng FIFO, chống bỏ đói xe thường khi có tối đa 3 xe ưu tiên liên tiếp. | Dùng một hàng đợi duy nhất và quét tìm xe thường mỗi lần gọi (tốn O(n)). |
| Xe rời hàng chờ (FR-07) | Duyệt tuyến tính `LinkedQueue.roi_hang` | `roi_hang` O(n) | Cho phép xoá đúng node đầu tiên khớp biển số ở đầu, giữa hoặc cuối hàng và cập nhật lại `head`/`tail`/`_size`. | Tái tạo lại hàng đợi mới (tốn bộ nhớ O(n) phụ không cần thiết). |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop` O(1); `dat_lich`/`huy_lich` O(n) | Mô hình Undo/Redo kinh điển với LIFO; khi có thao tác mới thì `clear()` ngăn xếp `_lam_lai`. | Sao chép toàn bộ `ds_lich` sau mỗi thao tác (tốn bộ nhớ O(n × số thao tác)). |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` O(1) | Tự động loại bỏ xe cũ nhất khi vượt quá 5 phần tử mà không cần code dịch mảng. | `list` kết hợp `pop(0)` (tốn O(n) dù n nhỏ và phải tự kiểm tra độ dài). |
| Tính tiền theo bậc (FR-08) | Danh sách tuple `BANG_GIA` + hàm đệ quy `tien_sac` | Đệ quy trên số bậc O(k) với k là số bậc | Cấu trúc rõ ràng, dễ mở rộng bậc giá mà không dùng vòng lặp theo đúng ràng buộc đề bài. | Dùng `if/elif` cứng theo từng con số (khó bảo trì khi thay đổi bảng giá). |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| `LinkedQueue.enqueue` | O(1) | Chỉ tạo một `Node` mới và cập nhật con trỏ `tail` (và `head` nếu rỗng). |
| `LinkedQueue.dequeue` | O(1) | Chỉ lấy giá trị tại `head`, dời `head` sang `head.next` và giảm `_size`. |
| `LinkedQueue.roi_hang` | O(n) | Trường hợp xấu nhất phải duyệt qua toàn bộ `n` node khi xe ở cuối hàng hoặc không tồn tại. |
| `LichSac.huy_lich` | O(n) | Phải tìm vị trí `vi_tri` của biển số và dịch các phần tử sau khi `pop(vi_tri)` trên `list`. |
| `LichSac.hoan_tac` (thao tác huỷ) | O(n) | Khi hoàn tác thao tác huỷ, `self.ds_lich.insert(vi_tri, bien_so)` phải dịch các phần tử phía sau. |
| `TramSac.xe_den` | O(n) | Phải kiểm tra trùng biển số bằng cách duyệt qua các xe đang chờ trong hai hàng. |
| `TramSac.goi_xe` | O(1) | Chỉ kiểm tra điều kiện đếm `_lien_tiep`, gọi `dequeue()` O(1) và `gan_day.append()` O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
       n | list.pop(0) (ms) | LinkedQueue (ms) |   deque (ms)
------------------------------------------------------------
   10000 |             15.7 |             12.4 |          0.9
   20000 |             59.3 |             24.7 |          1.8
   40000 |            229.3 |             52.7 |          3.8
```

Nhận xét: khi `n` gấp đôi, thời gian của `list.pop(0)` tăng khoảng **3.8–3.9 lần** (xấp xỉ $2^2 = 4$ lần), chứng tỏ tổng thời gian lấy hết `n` phần tử là $O(n^2)$ vì mỗi lần `pop(0)` phải dịch toàn bộ phần tử còn lại. Trong khi đó, `LinkedQueue.dequeue()` và `deque.popleft()` chỉ tăng khoảng **2.0–2.1 lần**, khớp với độ phức tạp $O(n)$ cho toàn bộ `n` lần lấy ($O(1)$ mỗi lần). Dù cùng là $O(1)$ mỗi thao tác, `collections.deque` nhanh hơn `LinkedQueue` khoảng **13–14 lần** nhờ được cài đặt bằng C và tận dụng bộ nhớ liên tục. Kết luận: với bài toán học tập tự cài CTDL thì dùng `LinkedQueue`, còn trong thực tế sản xuất của VoltGo nên ưu tiên `collections.deque`.

## 4. Phân tích mã do AI sinh (`ai_thong_ke.py`)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | Đúng | O(n) | Duyệt qua từng phiên sạc đúng một lần và cộng dồn `phien["kwh"]`. |
| `ai_bo_phien_xong` | **Sai** | $O(n^2)$ | Vừa duyệt vừa gọi `ds_phien.remove(phien)` trên chính list gốc nên vừa làm hỏng `ds_phien` vừa bỏ sót phần tử khi hai phiên `"xong"` đứng liền nhau. |
| `ai_dem_luot` | Đúng kết quả nhưng kém hiệu quả | $O(n^2)$ | Trong mỗi vòng lặp lại tạo list tạm `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` (mỗi lần O(n)). |
