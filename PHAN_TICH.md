# Phân tích và thiết kế hệ thống tính tiền điện bậc thang

## 1. Dữ liệu vào và kết quả

Mỗi hộ được lưu dưới dạng `[mã, tên, chỉ số cũ, chỉ số mới]`. Mã và tên là chuỗi, hai chỉ số là số nguyên. Điện tiêu thụ bằng chỉ số mới trừ chỉ số cũ. Tiền được tính bằng đồng theo bảng giá minh họa của đề, chưa gồm VAT.

| Chức năng | Dữ liệu vào | Kết quả khi hợp lệ | Trường hợp đặc biệt |
|---|---|---|---|
| 1.1. Xem mọi hộ | Danh sách hộ hiện tại | In mã, tên, số kWh và tiền điện của từng hộ theo thứ tự trong sổ. | Hộ có hai chỉ số bằng nhau hiển thị `0 kWh` và `0đ`. |
| 1.2. Xem chi tiết bậc | Mã khách hàng dạng chuỗi | In từng dòng `Bậc <i>: <kWh> kWh = <tiền>` cho các bậc có dùng điện. | Dùng 0 kWh thì in `Tháng này không dùng điện.`. Mã không có thì in `Lỗi: Không có khách hàng <MÃ>`. |
| 2. Ghi chỉ số mới | Mã khách hàng và chuỗi chỉ số mới | Cập nhật chỉ số mới rồi in `Đã ghi <mã>: <kWh> kWh, <tiền>.` | Kiểm tra mã, định dạng số và giới hạn chỉ số trước khi ghi. |
| 3. Tổng tiền cả tổ | Danh sách hộ hiện tại và bảng giá | In tổng tiền điện của các hộ. Mỗi hộ được tính bậc thang riêng trước khi cộng tiền. | Danh sách rỗng có tổng bằng `0đ`. |
| 4. Hộ dùng nhiều điện nhất | Danh sách hộ hiện tại | In mã, tên và số kWh của hộ có mức tiêu thụ cao nhất. | Khi bằng nhau, lấy hộ đứng trước. Danh sách rỗng thì `top_user` trả `None`. |
| 5. Thoát | Lựa chọn `5` | In `Đã chốt sổ ghi điện. Tạm biệt!` rồi kết thúc. | |

Mã nhập được bỏ khoảng trắng hai đầu và đổi sang chữ hoa. Ví dụ `" pe004 "` tìm được hộ `PE004`.

Các lỗi khi ghi chỉ số:

- Mã không có → `Lỗi: Không có khách hàng <MÃ>`.
- Chỉ số rỗng, âm, có chữ hoặc có phần thập phân → `Lỗi: Chỉ số phải là số nguyên không âm`.
- Chỉ số mới nhỏ hơn chỉ số cũ → `Lỗi: Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)`.
- Chỉ số mới bằng chỉ số cũ là hợp lệ. Ví dụ hộ PE002 có chỉ số cũ 880. Ghi 880 thì dùng 0 kWh, còn ghi 879 thì báo lỗi.

Menu phụ nhập sai in `Lựa chọn không hợp lệ.`. Menu chính nhập sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 2. Luồng chương trình

1. Gọi `make_customers()` một lần để tạo sổ ban đầu. Mọi chức năng trong cùng lần chạy dùng chung sổ này.
2. Hiện menu chính và đọc lựa chọn.
3. Nếu xem tiền, mở menu phụ. Xem toàn bộ dùng `usage` và `bill`. Xem một hộ thì tìm mã rồi gọi `breakdown`.
4. Nếu ghi chỉ số, tìm hộ, đọc số nguyên không âm rồi so sánh với chỉ số cũ ở vị trí 2. Khi hợp lệ mới ghi vào vị trí 3.
5. Nếu chọn tổng tiền hoặc hộ dùng nhiều nhất, gọi `total_bill` hoặc `top_user` với dữ liệu hiện tại.
6. Sau khi in kết quả hoặc thông báo lỗi, quay về menu chính. Lựa chọn 5 kết thúc chương trình.

## 3. Bốn hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `bill` | Hết kWh hoặc hết bậc thì trả `0`. | Tính tiền bậc đầu rồi cộng với tiền phần kWh còn lại ở các bậc sau. Bậc cuối có giới hạn `None` nên nhận toàn bộ kWh còn lại. | Mỗi lần bỏ một bậc đã xử lý. |
| `breakdown` | Hết kWh hoặc hết bậc thì trả `[]`. | Tạo dòng `(bậc, kWh dùng, tiền)` rồi ghép trước danh sách chi tiết của các bậc sau. | Số bậc còn lại giảm sau mỗi lần gọi. |
| `total_bill` | Danh sách rỗng trả `0`. Một hộ thì trả tiền của hộ đó. | Chia danh sách thành hai nửa, tính tổng tiền mỗi nửa rồi cộng lại. | Mỗi nửa có ít hộ hơn cho tới khi chỉ còn một hộ. |
| `top_user` | Danh sách rỗng trả `None`. Một hộ thì trả chính hộ đó. | Tìm hộ dùng nhiều nhất ở mỗi nửa rồi so sánh số kWh. Dùng `>=` để chọn hộ bên trái nếu bằng nhau. | Kích thước mỗi nửa giảm sau mỗi lần gọi. |

### Chạy tay `bill(230, TIERS)`

| Tầng | kWh khi vào | Bậc | kWh tính ở bậc | Tiền bậc | kWh chuyển tiếp |
|---:|---:|---|---:|---:|---:|
| 1 | 230 | 1 | 50 | 50 × 1.893 = 94.650đ | 180 |
| 2 | 180 | 2 | 50 | 50 × 1.956 = 97.800đ | 130 |
| 3 | 130 | 3 | 100 | 100 × 2.271 = 227.100đ | 30 |
| 4 | 30 | 4 | 30 | 30 × 2.860 = 85.800đ | 0 |
| 5 | 0 | Cơ sở | 0 | 0đ | Dừng |

Khi các lời gọi trả về, tiền được cộng lần lượt thành 0đ, 85.800đ, 312.900đ, 410.700đ và cuối cùng là **505.350đ**.

Các mốc dùng để kiểm tra ranh giới:

| Điện tiêu thụ | Tiền mong đợi | Giải thích |
|---:|---:|---|
| 0 kWh | 0đ | Danh sách chi tiết rỗng. |
| 50 kWh | 94.650đ | Vừa hết bậc 1. |
| 51 kWh | 96.606đ | Thêm 1.956đ cho 1 kWh ở bậc 2. |
| 400 kWh | 1.025.250đ | Vừa hết bậc 5. |
| 401 kWh | 1.028.552đ | Thêm 3.302đ cho 1 kWh ở bậc 6. |

## 4. Độ sâu đệ quy

`bill` đi qua từng bậc. Với bậc cuối không giới hạn, toàn bộ lượng điện còn lại được tính trong một lần. Do đó độ sâu phụ thuộc vào số bậc được dùng. Với bảng 6 bậc, hàm có tối đa 7 khung nếu tính cả lời gọi cơ sở. `bill(230, TIERS)` có 5 khung như bảng chạy tay.

Với `total_bill`, nếu mỗi lần xử lý một hộ rồi gọi tiếp cho toàn bộ phần còn lại, độ sâu tăng tuyến tính theo số hộ. Khi có 2.000 hộ, cách đó có thể vượt giới hạn đệ quy của Python và gây `RecursionError`.

Bản này chia đôi danh sách. Với n hộ, độ sâu riêng của `total_bill` là O(log n). Với 2.000 hộ, nhánh sâu nhất có 12 khung `total_bill`. Khi đến một hộ, hàm gọi thêm `bill` với số khung giới hạn theo số bậc. Mọi hộ vẫn được tính tiền đúng một lần. Các lát cắt dùng để chia đôi có phát sinh chi phí sao chép tham chiếu.