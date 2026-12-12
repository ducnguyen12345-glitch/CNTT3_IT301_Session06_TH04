# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lộ trình | `route` (list[str]) | In các điểm theo thứ tự, đánh số từ 1 | Lộ trình rỗng: `Lộ trình chưa có điểm dừng.` |
| Chèn điểm dừng | `route` (list), `pos` (int), `name` (str) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` | Sai vị trí: `Vị trí phải từ 1 đến <n+1>`; sai tên: `Tên điểm dừng phải có từ 1 đến 40 ký tự`; không phải số nguyên: `Vị trí phải là số nguyên` |
| Xóa điểm dừng | `route` (list), `pos` (int) | `Đã xóa <tên> (dịch <k> điểm).` | Sai vị trí hoặc lộ trình rỗng: `Vị trí phải từ 1 đến <n>`; không phải số nguyên: `Vị trí phải là số nguyên` |
| Đảo ngược lộ trình | `route` (list) | `Đã đảo ngược (<k> lần đổi chỗ).` | Lộ trình rỗng vẫn xử lý được, số lần đổi chỗ bằng 0 |
| Xoay lộ trình | `route` (list), `k` (int) | `Đã xoay (<k> lần đổi chỗ).` | Sai vị trí: `Vị trí phải từ 1 đến <n>`; không phải số nguyên: `Vị trí phải là số nguyên` |
| Thoát | Lựa chọn menu (int) | `Chúc tài xế giao hàng thuận lợi!` | Menu chính sai: `Lựa chọn không hợp lệ.` hoặc `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo lộ trình bằng `make_route()`.
2. Hiển thị menu chính và yêu cầu tài xế chọn chức năng.
3. Xử lý theo lựa chọn:
   - Chọn 1: Duyệt list và hiển thị các điểm dừng theo thứ tự.
   - Chọn 2: Nhập vị trí và tên điểm dừng, kiểm tra dữ liệu rồi gọi `insert_stop()`.
   - Chọn 3: Nhập vị trí, kiểm tra dữ liệu rồi gọi `remove_stop()`.
   - Chọn 4: Hiển thị menu phụ:
     - Chọn 1: Gọi `reverse_route()` để đảo ngược lộ trình.
     - Chọn 2: Nhập vị trí k rồi gọi `rotate_route()`.
   - Chọn 5: In lời chào và kết thúc chương trình.
4. Nếu dữ liệu không hợp lệ, bắt `ValueError` và in `Lỗi: <thông báo>`.
5. Quay lại menu chính sau mỗi thao tác, không để lỗi nhập liệu làm dừng chương trình.

## 3. Số điểm phải dịch

Giả sử lộ trình ban đầu có n điểm dừng.

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---:|---:|---:|---|
| Chèn | n điểm | Khoảng n/2 điểm | 0 điểm | O(n) |
| Xóa | n - 1 điểm | Khoảng n/2 điểm | 0 điểm | O(n) |

- Chèn: Phải dịch các phần tử từ cuối lộ trình về phía sau để tạo chỗ trống. Chèn càng gần đầu thì số điểm phải dịch càng nhiều.
- Xóa: Phải dịch các phần tử phía sau về phía trước để lấp vị trí bị xóa. Xóa càng gần cuối thì số điểm phải dịch càng ít.
- Trường hợp xấu nhất, cả hai thao tác đều có độ phức tạp O(n).

## 4. Xoay bằng ba lần đảo

Lộ trình ban đầu:

`[Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]`

Với k = 3, chia lộ trình thành hai đoạn:

- Đoạn đầu: Hai điểm trước vị trí k.
- Đoạn sau: Các điểm từ vị trí k đến cuối.

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu (chỉ số 0 đến 1) | [Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền] |
| Đảo đoạn sau (chỉ số 2 đến 4) | [Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà] |
| Đảo cả list | [Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành] |

**Vì sao ba lần đảo cho kết quả đúng?**
Đầu tiên, đảo riêng hai đoạn để thay đổi thứ tự bên trong mỗi đoạn. Sau đó đảo toàn bộ lộ trình để đưa hai đoạn về đúng thứ tự mong muốn, đồng thời giữ nguyên thứ tự ban đầu của các điểm trong từng đoạn.

**Số lần đổi chỗ:**

Với n điểm và vị trí bắt đầu k:

- Đảo đoạn đầu: ⌊(k - 1) / 2⌋ lần.
- Đảo đoạn sau: ⌊(n - k + 1) / 2⌋ lần.
- Đảo cả list: ⌊n / 2⌋ lần.

Tổng số lần đổi chỗ:

`⌊(k - 1) / 2⌋ + ⌊(n - k + 1) / 2⌋ + ⌊n / 2⌋`

Độ phức tạp thời gian: O(n).

**Bộ nhớ phụ:**

- Ba lần đảo: O(1), chỉ sử dụng một số biến tạm và hai chỉ số, không tạo list mới.
- Cách cắt lát: O(n), phải tạo list mới để lưu dữ liệu.

==> Phương pháp ba lần đảo phù hợp với lộ trình có hàng trăm nghìn điểm dừng vì tiết kiệm bộ nhớ và thao tác trực tiếp trên list ban đầu.