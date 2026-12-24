# Phân tích lỗi: thứ tự gọi khách lên xe

## 1. Chạy tay mã hiện tại

| Vòng | app còn lại | counter còn lại | Cặp so sánh | result |
|----|----|----|----|----|
| 1 | `[('07:05','V512'), ('07:20','V430'), ('08:00','V601')]` | `[('07:05','V108'), ('07:40','V220'), ('09:10','V305')]` | `('07:05','V512') <= ('07:05','V108')`  **False** | `['V10228']` |
| 2 | `[('07:05','V512'), ('07:20','V430'), ('08:00','V601')]` | `[('07:40','V220'), ('09:10','V305')]` | `('07:05','V512') <= ('07:40','V220')`  **True** | `['V108', 'V512']` |
| 3 | `[('07:20','V430'), ('08:00','V601')]` | `[('07:40','V220'), ('09:10','V305')]` | `('07:20','V430') <= ('07:40','V220')` **True** | `['V108', 'V512', 'V430']` |
| 4 | `[('08:00','V601')]` | `[('07:40','V220'), ('09:10','V305')]` | `('08:00','V601') <= ('07:40','V220')`  **False** | `['V108', 'V512', 'V430', 'V220']` |
| 5 | `[('08:00','V601')]` | `[('09:10','V305')]` | `('08:00','V601') <= ('09:10','V305')`  **True** | `['V108', 'V512', 'V430', 'V220', 'V601']` |

## 2. Lỗi cùng giờ đặt

Trong mã cũ, điều kiện là `app[0] <= counter[0]`. Ở bước đầu, hai phần tử đầu là `("07:05", "V512")` và `("07:05", "V108")`.

Python so tuple từ trái sang phải  (`"V512"` với `"V108"`). Vì `"V108" < "V512"`, biểu thức trả về `False`, nên nhánh `else` chạy và lấy vé quầy `V108` trước.

## 3. Lỗi bỏ sót khách

Cả hai vòng `for` đều lặp trên `app`, nên nếu `app` còn vé thì vé còn lại của `app` vẫn được nối vào `result`

```python
for time, code in app:
    result.append(code)
```

## 4. Lỗi sửa list vào và cách dùng chỉ số

Hàm cũ dùng `pop(0)` rút thẳng phần tử khỏi hai list đầu vào. Sau 5 vòng `while`, `app` bị rút hết cả 3 vé (`len(app) == 0`), còn `counter` bị rút `V108` và `V220` nên chỉ còn `("09:10", "V305")` (`len(counter) == 1`)

Tốn O(n) bước (khoảng $n - 1$ phép dịch chuyển phần tử sang trái để lấp chỗ trống ở đầu list).

## 5. Lỗi ứng với bước nào

**So sánh theo đúng tiêu chí ưu tiên** khi chọn phần tử nhỏ hơn ở đầu hai nguồn  - `app[0] <= counter[0]`

Bất biến  , không sửa đầu vào - `pop(0)`

**Nối phần còn lại của cả hai bên** sau khi một bên kết thúc - `for` cuối lặp nhầm `app`

## 6. Số phép so sánh và độ phức tạp

vòng `while i < n and j < m` thực hiện **5 lần so sánh giờ đặt**



## 7. Nếu đổi quy định cùng giờ

rong bản dùng chỉ số `app[i][0] <= counter[j][0]` đổi thành `app[i][0] < counter[j][0]` — tức là **bỏ đúng 1 ký tự** `=` (hoặc đổi `<=` thành `<`).

## 8. Bộ dữ liệu thử

| Lần lặp | `app` (còn lại) | `counter` (còn lại) | Cặp so sánh | Nhánh chạy & thao tác | `result` sau bước |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `[('07:05','V512'), ('07:20','V430'), ('08:00','V601')]` | `[('07:05','V108'), ('07:40','V220'), ('09:10','V305')]` | `('07:05','V512') <= ('07:05','V108')` → **False** | `counter.pop(0)[1]` | `['V108']` |
| 2 | `[('07:05','V512'), ('07:20','V430'), ('08:00','V601')]` | `[('07:40','V220'), ('09:10','V305')]` | `('07:05','V512') <= ('07:40','V220')` → **True** | `app.pop(0)[1]` | `['V108', 'V512']` |
| 3 | `[('07:20','V430'), ('08:00','V601')]` | `[('07:40','V220'), ('09:10','V305')]` | `('07:20','V430') <= ('07:40','V220')` → **True** | `app.pop(0)[1]` | `['V108', 'V512', 'V430']` |
| 4 | `[('08:00','V601')]` | `[('07:40','V220'), ('09:10','V305')]` | `('08:00','V601') <= ('07:40','V220')` → **False** | `counter.pop(0)[1]` | `['V108', 'V512', 'V430', 'V220']` |
| 5 | `[('08:00','V601')]` | `[('09:10','V305')]` | `('08:00','V601') <= ('09:10','V305')` → **True** | `app.pop(0)[1]` | `['V108', 'V512', 'V430', 'V220', 'V601']` |

