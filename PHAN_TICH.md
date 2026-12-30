# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số chuyến từng giờ | Không nhập | `<giờ>h: <số> chuyến` từng giờ, cuối cùng `Có 24 giờ` | Không có lỗi; list gốc giữ nguyên (bẫy 4) |
| 2. Khung giờ đông nhất | k (chuỗi, đổi sang int) | `Đông nhất: 17h-19h, 1410 chuyến` | k = 1: `8h-8h, 510 chuyến` (bẫy 1); k = 24: `0h-23h` (bẫy 2); k = 0, 25, `abc`: `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` (bẫy 3) |
| 3. Khung giờ vắng nhất | k | `Vắng nhất: 2h-4h, 45 chuyến` | k = 24: `Vắng nhất: 0h-23h, 5550 chuyến`; k không hợp lệ: cùng thông báo lỗi |
| 4. Trung bình trượt | k | `Trung bình trượt 6 giờ (19 khung): 28.3 51.7 ...` | k = 24: `(1 khung): 231.2`; k không hợp lệ: cùng thông báo lỗi |
| 5. Thoát | Không nhập | `Tạm biệt!` | Nhập khác 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Các hàm nghiệp vụ: k không hợp lệ thì `window_sums` và `moving_average` trả list rỗng, `busiest` và `quietest` trả `None`. Không hàm nào sửa list `trips` (bẫy 4). Dữ liệu lớn (bẫy 5) xử lý bằng cửa sổ trượt.

## 2. Luồng chương trình

```
B1. trips = make_trips(); n = số phần tử
B2. Lặp mãi:
    B2.1. In menu, đọc lựa chọn
    B2.2. Lựa chọn 1: in từng giờ, in "Có n giờ"
    B2.3. Lựa chọn 2, 3, 4:
          - Đọc k, gọi check_window
          - Nếu ValueError: in "Lỗi: <thông báo>", quay lại B2.1
          - Gọi busiest / quietest / moving_average, in kết quả
    B2.4. Lựa chọn 5: in "Tạm biệt!", dừng
    B2.5. Lựa chọn khác: in thông báo không hợp lệ
```

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

Các bước:

- B1. n = số phần tử. Nếu k < 1 hoặc k > n thì trả list rỗng.
- B2. tong = tổng k phần tử đầu; ket_qua = [tong].
- B3. Cho i chạy từ k đến n - 1:
  - B3.1. tong = tong + trips[i] - trips[i - k]
  - B3.2. Thêm tong vào ket_qua.
- B4. Trả ket_qua.

Lưu đồ:

```
[Bắt đầu] -> [k < 1 hoặc k > n?] --Có--> [Trả list rỗng] -> [Kết thúc]
                  |Không
                  v
       [tong = tổng k phần tử đầu; ket_qua = [tong]; i = k]
                  v
            [i < n?] --Không--> [Trả ket_qua] -> [Kết thúc]
                  |Có
                  v
   [tong = tong + trips[i] - trips[i-k]; thêm tong vào ket_qua; i = i + 1]
                  |
                  +--> quay lại [i < n?]
```

Chạy tay với k = 3 (năm khung đầu):

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---|
| 0h-2h | (tính trực tiếp 40 + 25 + 15) | không có | 80 |
| 1h-3h | giờ 3: 10 | giờ 0: 40 | 80 + 10 - 40 = 50 |
| 2h-4h | giờ 4: 20 | giờ 1: 25 | 50 + 20 - 25 = 45 |
| 3h-5h | giờ 5: 60 | giờ 2: 15 | 45 + 60 - 15 = 90 |
| 4h-6h | giờ 6: 180 | giờ 3: 10 | 90 + 180 - 10 = 260 |

## 4. Số khung; dấu so sánh trong busiest

- Có n giờ, khung k giờ thì khung bắt đầu ở giờ s = 0, 1, ..., n - k, nên có **n - k + 1** khung. Ví dụ n = 24, k = 3 có 22 khung; k = 1 có 24 khung; k = 24 có 1 khung.
- Nếu k > n thì khung đầu tiên đã cần giờ k - 1 mà list chỉ có đến giờ n - 1, nên không có khung nào (n - k + 1 <= 0). Hàm trả list rỗng hoặc None.
- Trong `busiest` dùng **`>`** (lớn hơn hẳn). Khung được duyệt từ sớm đến muộn, chỉ thay khung tốt nhất khi gặp khung lớn hơn hẳn. Ví dụ k = 1: giờ 8 có 510 chuyến được chọn trước; đến giờ 18 cũng 510 chuyến nhưng 510 > 510 sai nên không thay, kết quả vẫn là `8h-8h`. Nếu dùng `>=` thì giờ 18 thay giờ 8 và ra `18h-18h`, là lỗi của bản cũ. `quietest` tương tự với `<`.

## 5. Số phép cộng và Big-O

n = 300.000, k = 100.000, số khung = n - k + 1 = 200.001.

- **Bản cũ** (cộng lại từng khung): mỗi khung cộng k số, tức k - 1 = 99.999 phép cộng. Tổng khoảng 200.001 x 99.999 = **20.000.099.999 (xấp xỉ 2 x 10^10)** phép cộng. Big-O: **O(n x k)**.
- **Bản mới** (cửa sổ trượt): khung đầu cộng 99.999 lần; 200.000 khung còn lại mỗi khung 1 phép cộng và 1 phép trừ, tức 400.000 phép. Tổng khoảng **499.999 (xấp xỉ 5 x 10^5)** phép. Big-O: **O(n)**.

Bản mới nhanh hơn khoảng 40.000 lần, nên chạy trong dưới 2 giây.
