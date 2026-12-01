

## 1. Input/Output
- normalize(str): trả dạng chuẩn trong SUPPORTED; không hỗ trợ trả None.
- estimate_steps(str, int): trả số bước nguyên, tối thiểu 1; n <= 0 hoặc không hỗ trợ trả None.
- growth_ratio(str, int, int): trả tỉ lệ làm tròn 1 chữ số; một ước lượng lỗi thì trả None.
- fits_window(str, int, int, int): trả thông báo kịp/không kịp; không hỗ trợ thì giữ cách viết gốc, bỏ khoảng trắng hai đầu; n <= 0 thì báo lỗi dữ liệu.
- n = 1: mọi lớp trả 1 bước. Số lớn dùng int để giữ chính xác.

## 2. Chuẩn hóa
Thứ tự: bỏ mọi khoảng trắng → đổi N thành n → đổi ² thành ^2 → đổi o đầu thành O → đối chiếu SUPPORTED.

| Đầu vào | Bỏ trắng | Đổi N | Đổi 2 | Đổi o đầu | Kết quả |
|---|---|---|---|---|---|
| " o(log N) " | o(logN) | o(logn) | o(logn) | O(logn) | O(log n) |
| "O( n log n )" | O(nlogn) | O(nlogn) | O(nlogn) | O(nlogn) | O(n log n) |
| "O(n²)" | O(n²) | O(n²) | O(n^2) | O(n^2) | O(n^2) |

Không khớp dạng hỗ trợ thì trả None.

## 3. Mã giả estimate_steps
Chuẩn hóa độ phức tạp.
Nếu không hỗ trợ hoặc n <= 0: trả None.
Tính steps theo lớp: 1; halvings(n); n; n × halvings(n); n × n.
Trả max(1, steps).

Dùng halvings để đúng quy tắc chia nguyên của đề và tránh sai số log thực.

## 4. Tỉ lệ tăng
O(n): steps2 / steps1 = n2 / n1, sau đó làm tròn.

O(log n): tỉ nệ xấp xỉ log(n2) / log(n1), thường gần 1 khi n lớn và n tăng theo hệ số cố định. Ví dụ 1000 → 10000: round(13 / 9, 1) = 1.4.

## 5. Độ phức tạp
Theo mô hình coi phép toán số nguyên là O(1), chuỗi độ phức tạp có độ dài cố định:
- halvings: O(log n).
- estimate_steps: O(log n) với hai lớp chứa log; O(1) với các lớp còn lại; xấu nhất O(log n).

