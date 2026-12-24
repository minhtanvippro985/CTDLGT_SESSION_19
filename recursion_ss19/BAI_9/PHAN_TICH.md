# Phân tích và thiết kế: bộ sắp xếp kết quả tìm chuyến

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|----|----|----|----|
| merge_sort_by | items: list, key: callable | list mới xếp tăng theo key(x), ổn định | Rỗng/1 phần tử: bản sao mới; bằng nhau: giữ thứ tự gốc; không sửa items |
| sort_trips | trips: list\[tuple\], criterion: str | list mới theo CRITERIA (giá tăng, giờ sớm tăng; đánh giá cao giảm) | Sai tiêu chí: "Tiêu chí không hợp lệ: <norm>"; rỗng: \[\]; không sửa trips |
| summary | trips: list\[tuple\], criterion: str | "<norm>: FT1, FT2, ..." | Sai tiêu chí: "Tiêu chí không hợp lệ: <norm>"; rỗng: "Không có chuyến" |

## 2. Giải thuật merge_sort_by và lưu đồ

* **B1:** Nếu len(items) <= 1 → trả list(items).
* **B2:** Chia mid = len(items) // 2, gọi đệ quy left = merge_sort_by(items\[:mid\], key), right = merge_sort_by(items\[mid:\], key).
* **B3–B4:** Trộn bằng hai chỉ số i, j; dùng **key(left\[i\]) <= key(right\[j\])** để **bảo đảm tính ổn định** (lấy bên trái trước khi bằng khóa).
* **B5:** Nối phần dư của left và right → trả merged.

Luồng: items → len <= 1? (có: trả bản sao) → chia đôi → trộn (<=) → nối dư → trả merged.

## 3. Chiều giảm mà vẫn ổn định

* **Đổi dấu khóa (-key(x)):** Ba chuyến cùng 4.6 điểm (FT105, FT103, FT110) có khóa -4.6; trộn với <= giữ nguyên FT105, FT103, FT110.
* **Xếp tăng rồi đảo ngược:** Làm đảo thứ tự các chuyến bằng điểm thành FT110, FT103, FT105 (sai quy định).

## 4. Cây chia và các lần trộn (giá tăng)

* Gốc: \[FT105, FT101, FT108, FT103, FT102, FT110\]
* Chia: \[FT105, FT101, FT108\] + \[FT103, FT102, FT110\]
* Trộn trái: \[FT101, FT105, FT108\] | Trộn phải: \[FT102, FT103, FT110\]
* Trộn cuối: FT101, FT103, FT110, FT105, FT108, FT102

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|----|----|----|
| summary(trips, " Giờ Sớm ") | "giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105" | "giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105" |
| summary(trips, " Rẻ ") | "Tiêu chí không hợp lệ: rẻ" | "Tiêu chí không hợp lệ: rẻ" |
| summary(trips, "đánh giá cao") | "đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110" | "đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110" |
| sort_trips(trips, "giá tăng") (kiểm tra trips) | Giữ nguyên thứ tự gốc | Giữ nguyên thứ tự gốc |
| summary(\[\], "giá tăng") | "Không có chuyến" | "Không có chuyến" |
| sort_trips(trips_20k, "giá tăng") | Xong < 2s, đúng thứ tự | Xong < 2s, đúng thứ tự |

## 6. Độ phức tạp

* **Thời gian:** O(n \\log n) (mọi trường hợp).
* **Bộ nhớ phụ:** O(n).
* **Ước lượng (n = 20.000):** n log_2 n 2.86 10^5 phép so sánh Insertion sort xấu nhất 2.10^8.


