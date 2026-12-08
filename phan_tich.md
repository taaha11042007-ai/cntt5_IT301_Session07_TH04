# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| **Chức năng** | **Dữ liệu nhập (kiểu)** | **Kết quả in ra khi hợp lệ** | **Thông báo trong các bẫy** |
| ------------- | ----------------------- | ---------------------------- | --------------------------- |
| Xem lộ trình | `route` (list) | Danh sách điểm dừng được đánh số từ 1 | Lộ trình hiện tại đang trống. nếu danh sách rỗng |
| Chèn điểm dừng | `route` (list), `pos` (int), `name` (str) | Trả về số điểm đã dịch sang phải; CLI in thông báo chèn thành công | Vị trí phải từ 1 đến n+1; Tên điểm dừng phải có từ 1 đến 40 ký tự |
| Xóa điểm dừng | `route` (list), `pos` (int) | Trả về tên điểm đã xóa và số điểm đã dịch sang trái | Vị trí phải từ 1 đến n |
| Đảo đoạn | `route` (list), `i` (int), `j` (int) | Đảo đoạn tại chỗ và trả về số lần đổi chỗ | Không có bẫy riêng trong yêu cầu |
| Đảo lộ trình | `route` (list) | Đảo toàn bộ lộ trình và trả về số lần đổi chỗ | Danh sách rỗng trả về 0 lần đổi chỗ |
| Xoay lộ trình | `route` (list), `k` (int) | Xoay để điểm thứ k trở thành điểm đầu; trả về số lần đổi chỗ | Vị trí phải từ 1 đến n |
| Nhập vị trí | Chuỗi nhập từ bàn phím | Trả về số nguyên | Vị trí phải là số nguyên |
| Chọn menu | Chuỗi nhập từ bàn phím | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ hoặc yêu cầu nhập số từ 1 đến 5 |

## 2. Luồng chương trình

### Luồng chính

1. Tạo lộ trình ban đầu bằng `make_route()`.
2. Hiển thị menu gồm 5 lựa chọn.
3. Đọc lựa chọn của tài xế.
4. Nếu lựa chọn không phải số nguyên, thông báo lỗi và quay lại menu.
5. Nếu chọn 1, hiển thị lộ trình.
6. Nếu chọn 2, nhập vị trí và tên điểm dừng, gọi `insert_stop()`.
7. Nếu chọn 3, nhập vị trí, gọi `remove_stop()` và hiển thị điểm đã xóa.
8. Nếu chọn 4, hiển thị menu sắp xếp:
   - Chọn 1: gọi `reverse_route()` để đảo toàn bộ lộ trình.
   - Chọn 2: nhập vị trí k, gọi `rotate_route()` để xoay lộ trình.
9. Nếu dữ liệu không hợp lệ, hiển thị thông báo lỗi và tiếp tục menu.
10. Nếu chọn 5, in lời chào và kết thúc chương trình.

### Giả mã chèn điểm dừng

1. Nhận route, pos và name.
2. Kiểm tra pos có nằm trong khoảng 1 đến n+1 không.
3. Kiểm tra tên điểm dừng.
4. Thêm một ô trống vào cuối danh sách.
5. Duyệt từ cuối danh sách về vị trí cần chèn.
6. Dịch từng phần tử sang phải và tăng biến đếm.
7. Gán tên điểm dừng vào vị trí cần chèn.
8. Trả về số điểm đã dịch.

### Giả mã xóa điểm dừng

1. Nhận route và pos.
2. Kiểm tra pos có nằm trong khoảng 1 đến n không.
3. Lưu tên điểm dừng cần xóa.
4. Duyệt từ vị trí cần xóa đến phần tử kế cuối.
5. Dịch từng phần tử phía sau sang trái và tăng biến đếm.
6. Dùng `pop()` bỏ ô cuối danh sách.
7. Trả về tên điểm đã xóa và số điểm đã dịch.

### Giả mã xoay lộ trình

1. Kiểm tra k nằm trong khoảng 1 đến n.
2. Đảo đoạn từ đầu danh sách đến trước vị trí k.
3. Đảo đoạn từ vị trí k đến cuối danh sách.
4. Đảo toàn bộ danh sách.
5. Cộng số lần đổi chỗ của cả ba lần đảo.
6. Trả về tổng số lần đổi chỗ.

## 3. Số điểm phải dịch

Với danh sách có n điểm dừng:

- Chèn tại vị trí p phải dịch n-p+1 điểm sang phải.
- Xóa tại vị trí p phải dịch n-p điểm sang trái.

| **Thao tác** | **Vị trí 1** | **Giữa** | **Cuối** | **Big-O** |
| ------------ | ------------ | -------- | -------- | --------- |
| Chèn | n điểm | Khoảng n/2 điểm | 0 điểm | O(n) |
| Xóa | n-1 điểm | Khoảng n/2 điểm | 0 điểm | O(n) |

Giải thích:

- Chèn đầu danh sách phải dịch toàn bộ n phần tử.
- Chèn giữa danh sách phải dịch các phần tử từ cuối về vị trí chèn.
- Chèn cuối danh sách không phải dịch phần tử nào.
- Xóa đầu danh sách phải dịch n-1 phần tử sang trái.
- Xóa giữa danh sách phải dịch các phần tử đứng sau vị trí bị xóa.
- Xóa cuối danh sách không phải dịch phần tử nào.

Trong trường hợp xấu nhất, chèn và xóa đều có độ phức tạp O(n). Nếu thao tác ở cuối danh sách thì số lần dịch là 0.

## 4. Xoay bằng ba lần đảo

Lộ trình ban đầu:

`[Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]`

Cần xoay để điểm dừng thứ 3 trở thành điểm đầu.

| **Bước** | **Lộ trình sau bước** |
| -------- | --------------------- |
| Ban đầu | Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn đầu | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn sau | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Thảo Điền, Landmark 81 |
| Đảo cả list | Nhà thờ Đức Bà, Thảo Điền, Landmark 81, Kho Quận 1, Chợ Bến Thành |

Kết quả cuối cùng:

`[Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành]`

Số lần đổi chỗ:

- Đảo đoạn đầu có 2 phần tử nên đổi chỗ 1 lần.
- Đảo đoạn sau có 3 phần tử nên đổi chỗ 1 lần.
- Đảo toàn bộ 5 phần tử nên đổi chỗ 2 lần.
- Tổng cộng: 1 + 1 + 2 = 4 lần đổi chỗ.

Với danh sách n phần tử và vị trí xoay k, số lần đổi chỗ là:

`floor((k-1)/2) + floor((n-k+1)/2) + floor(n/2)`

Độ phức tạp thời gian: O(n), vì mỗi phần tử được xử lý tối đa một số lần cố định.

Bộ nhớ phụ: O(1), vì thao tác đổi chỗ trực tiếp trên danh sách ban đầu, không tạo danh sách mới và không dùng cắt lát.
