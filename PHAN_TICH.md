# Phân tích và thiết kế: dọn danh sách đơn tại chỗ

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `remove_cancelled` | `orders`: list các tuple (mã đơn, trạng thái) | Số đơn đã hủy | Không có đơn hủy trả 0, toàn bộ đơn hủy thì xóa hết và trả số đơn ban đầu |
| `keep_last` | `orders`: list, `k`: int | Số đơn đã bỏ | k lớn hơn hoặc bằng số đơn trả 0, k bằng 0 hoặc âm thì xóa hết và trả số đơn ban đầu |
| `cleanup_message` | `orders`: list, `k`: int | Chuỗi thông báo số đơn hủy, số đơn bỏ và số đơn còn lại | Vẫn xử lý đúng khi list rỗng, không có đơn hủy hoặc k nằm ngoài giới hạn |

## 2. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch

Bản cũ duyệt list bằng vòng lặp `for` rồi gọi `remove()` khi gặp đơn hủy

Khi gặp GF2, chương trình xóa GF2 khiến GF3 bị dồn sang vị trí của GF2. Nhưng vòng lặp tiếp tục sang vị trí tiếp theo nên GF3 bị bỏ qua

Với ví dụ ban đầu, lần xóa GF2 phải dịch 5 tham chiếu, sau đó nếu xóa GF6 thì phải dịch thêm 1 tham chiếu, tổng cộng 6 tham chiếu

Ngoài ra, mỗi lần gọi `remove()` phải tìm lại phần tử từ đầu danh sách nên khi có nhiều đơn hủy chương trình sẽ chạy chậm

## 3. Cách dọn một lượt; chạy tay ví dụ

Tớ sử dụng hai biến `read` và `write` để xử lý danh sách

- [ ] `read` dùng để duyệt từng đơn trong danh sách
- [ ] `write` đánh dấu vị trí ghi đơn chưa bị hủy
- [ ] Nếu đơn chưa hủy thì chép vào vị trí `write` rồi tăng `write`
- [ ] Nếu đơn đã hủy thì bỏ qua
- [ ] Sau khi duyệt hết, dùng `del orders[write:]` để xóa phần thừa ở cuối

Chạy tay với danh sách ban đầu:

| Bước | Chỉ số đọc | Chỉ số ghi | List |
|---|---|---|---|
| Ban đầu | - | - | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Đọc GF1 | 0 | 0 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Bỏ GF2 | 1 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Bỏ GF3 | 2 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Giữ GF4 | 3 | 1 | GF1, GF4, GF3, GF4, GF5, GF6, GF7 |
| Giữ GF5 | 4 | 2 | GF1, GF4, GF5, GF4, GF5, GF6, GF7 |
| Bỏ GF6 | 5 | 3 | GF1, GF4, GF5, GF4, GF5, GF6, GF7 |
| Giữ GF7 | 6 | 3 | GF1, GF4, GF5, GF7, GF5, GF6, GF7 |

Sau khi duyệt xong, xóa phần tử từ vị trí 4 trở đi, kết quả còn GF1, GF4, GF5, GF7

## 4. keep_last có ghi đè không

Không bị ghi đè đơn chưa kịp dời vì vòng lặp chạy từ trái sang phải, vị trí đích luôn nhỏ hơn vị trí nguồn khi cần bỏ bớt đơn cũ

Sau khi dời k đơn cuối lên đầu, chương trình dùng `del orders[k:]` để xóa phần thừa

Nếu viết `orders = [o for o in orders if not is_cancelled(o[1])]` thì sẽ tạo ra một list mới và gán lại cho biến `orders`, không đáp ứng yêu cầu sửa tại chỗ

Có thể kiểm tra bằng `same is orders`, nếu gán list mới thì biến bên ngoài vẫn tham chiếu đến list cũ

Lệnh `del orders[write:]` xóa phần tử thừa ở cuối, tối đa n phần tử. Thao tác này không phải dồn các phần tử phía sau nên vẫn giữ độ phức tạp O(n)

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| 7 đơn trong ví dụ, có 3 đơn hủy | Còn GF1, GF4, GF5, GF7; xóa 3 đơn | Đạt |
| Không có đơn hủy: A DONE, B PENDING | Giữ nguyên, trả 0 | Đạt |
| Toàn bộ đơn đều hủy | List rỗng, trả 2 | Đạt |
| List A, B, C; giữ k = 5 | Giữ nguyên, trả 0 | Đạt |
| List A, B, C; giữ k = 0 | List rỗng, trả 3 | Đạt |
| List A, B, C; giữ k = -1 | List rỗng, trả 3 | Đạt |
| List A, B, C; giữ k = 2 | Còn B, C; trả 1 | Đạt |

## 6. Độ phức tạp

| Cách | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Bản cũ | O(n²) | O(1) |
| remove_cancelled | O(n) | O(1) |
| keep_last | O(n) | O(1) |

Bản cũ có thể phải tìm và dịch lại nhiều lần khi xóa đơn nên trường hợp xấu nhất là O(n²)

`remove_cancelled` chỉ duyệt mỗi đơn một lần, còn `keep_last` chỉ dời các đơn cuối lên đầu và xóa phần dư nên cả hai đều có độ phức tạp O(n)

Hai hàm đều sửa trực tiếp list ban đầu, không tạo list mới nên bộ nhớ phụ là O(1)