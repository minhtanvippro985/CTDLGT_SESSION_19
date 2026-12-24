def merge(left , right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] > right[j]:
            result.append(right[j])
            j += 1 
        else : 
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(list_arr):
    if len(list_arr) <= 1:
        return list_arr[:]

    mid = len(list_arr) // 2
    left = merge_sort(list_arr[:mid])
    right = merge_sort(list_arr[mid:])
    return merge(left , right)



array = [5 , 1, 2 ,2 , 7 ,8 ,9 , 10]

print(merge_sort(array))


# Tư tưởng merge_sort(list_arr)
# Áp dụng chia để trị (Divide and Conquer) theo hướng từ trên xuống (top-down): cắt mảng tại điểm giữa mid thành hai phần nhỏ hơn, đệ quy cho đến bài toán cơ sở ($\le 1$ phần tử, coi như đã có thứ tự), rồi quay lui để gộp.
# Tách biệt rõ hai vai trò: merge_sort lo cấu trúc phân chia và đệ quy, còn merge chịu trách nhiệm khôi phục trật tự.
# Tạo mảng mới ở mỗi bước cắt/trộn nên giữ nguyên mảng gốc (không sắp xếp tại chỗ / out-of-place).



# Tư tưởng merge(left, right)
# Khai thác bất biến đầu vào: hai danh sách con đã được sắp xếp sẵn, nên phần tử nhỏ nhất toàn cục của phần chưa xử lý luôn nằm ở đầu một trong hai danh sách.
# Dùng hai con trỏ tuyến tính (i, j) để chọn lần lượt giá trị nhỏ nhất hiện hành 
# tránh phải duyệt lại hay sắp xếp lại từ đầu.
# Giữ tính ổn định (stability) bằng cách dồn phần bằng nhau sang nhánh else
# (ưu tiên left[i]), và tận dụng tính đã sắp xếp của phần dư bằng extend sau khi một phía cạn phần tử.