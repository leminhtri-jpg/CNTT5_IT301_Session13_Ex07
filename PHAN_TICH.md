# Bài 7 – Phân tích lỗi gom chuyến theo quận trên bảng điều phối Xanh SM

## 1. Chạy tay bảy chuyến với mã gốc

Ba khóa `Ba Đình`, `Cầu Giấy` và `Hai Bà Trưng` cùng trỏ tới một list L.
Vì vậy, cột L dưới đây ghi giá trị của cả ba khóa sau mỗi chuyến.
Cột cuối cho biết số đối tượng list khác nhau mà `groups` đang giữ.
Dấu — nghĩa là khóa `"Khác"` chưa xuất hiện.

| Chuyến và quận đón | L dùng chung cho ba quận | `groups["Khác"]` | Số list |
|---|---|---|---:|
| CX101 – Ba Đình | `['CX101']` | — | 1 |
| CX102 – Cầu Giấy | `['CX101', 'CX102']` | — | 1 |
| CX103 – Ba Đình | `['CX101', 'CX102', 'CX103']` | — | 1 |
| CX104 – Long Biên | `['CX101', 'CX102', 'CX103']` | `['CX104']` | 2 |
| CX105 – Cầu Giấy | `['CX101', 'CX102', 'CX103', 'CX105']` | `['CX104']` | 2 |
| CX106 – Ba Đình | `['CX101', 'CX102', 'CX103', 'CX105', 'CX106']` | `['CX104']` | 2 |
| CX107 – Gia Lâm | `['CX101', 'CX102', 'CX103', 'CX105', 'CX106']` | `['CX107']` | 2 |

Sau CX107, dict có 4 khóa nhưng chỉ giữ 2 list. List chứa CX107 đã thay thế list chứa CX104.

Để kiểm chứng, chạy đoạn sau ngay sau lệnh tạo `groups` trong kịch bản mẫu của từng phiên bản.

```python
print(id(groups["Ba Đình"]) == id(groups["Cầu Giấy"]) == id(groups["Hai Bà Trưng"]))
print(len({id(codes) for codes in groups.values()}))
```

| Phiên bản | Ba quận cùng trỏ tới một list | Số giá trị `id` khác nhau |
|---|---|---:|
| Mã gốc | `True` | 2 |
| Sau khi sửa | `False` | 4 |

Các giá trị `id` cụ thể có thể thay đổi giữa các lần chạy. Đếm số `id` khác nhau giúp kiểm tra trực tiếp số list riêng biệt.

## 2. Vì sao các quận dùng chung list

Trong `dict.fromkeys(districts, [])`, Python tạo `[]` đúng một lần rồi gán cùng tham chiếu cho mọi khóa. Khi thêm CX101 vào list của Ba Đình, hai quận còn lại cũng thấy CX101.

Cách khởi tạo sau tạo một list mới ở mỗi lượt duyệt và giữ đủ các quận chưa có chuyến.

```python
groups = {district: [] for district in districts}
```

## 3. Lỗi của khóa "Khác"

Dòng `groups["Khác"] = [code]` thay toàn bộ giá trị cũ bằng list chỉ chứa chuyến vừa đọc. Khi gặp CX107, mã gốc làm mất CX104.

Trong nhánh `else`, dùng `setdefault` để lấy list hiện có hoặc tạo list ở lần đầu, sau đó thêm mã vào cuối.

```python
groups.setdefault("Khác", []).append(code)
```

Có thể viết tương đương bằng `if`.

```python
if "Khác" not in groups:
    groups["Khác"] = []
groups["Khác"].append(code)
```

Cả hai cách đều mất O(1) trung bình cho mỗi chuyến ngoài danh sách. Phép tra khóa trong dict mất O(1) trung bình và `append` mất O(1) khi tính bình quân trên nhiều lần thêm.

## 4. Chọn quận có nhiều chuyến nhất

`max(groups, key=len)` duyệt các khóa và so độ dài tên. Trong dữ liệu mẫu, Ba Đình dài 7 ký tự, Cầu Giấy dài 8, Hai Bà Trưng dài 12 và Khác dài 4. Vì thế mã cũ chọn Hai Bà Trưng dù quận này không có khách.

Bản sửa duyệt các cặp tên quận và danh sách mã chuyến đúng một lần.

```python
def busiest(groups):
    best_district = None
    max_count = -1

    for district, codes in groups.items():
        count = len(codes)
        if count > max_count:
            best_district = district
            max_count = count

    return best_district
```

Sau khi gom đúng, số chuyến lần lượt là 3, 2, 0 và 2 nên Ba Đình đứng đầu. Nếu dict rỗng, vòng lặp chạy 0 lần và hàm trả `None`. Khi tất cả các list đều rỗng, số đếm ban đầu −1 giúp quận đầu tiên được chọn với 0 chuyến.

## 5. Quy tắc khi bằng nhau

Dấu `>` chỉ đổi kết quả khi gặp nhóm có nhiều chuyến hơn. Dùng `>=` sẽ khiến nhóm đứng sau thay thế nhóm đứng trước nếu cả hai cùng đạt số chuyến cao nhất. Nếu cả Ba Đình và Cầu Giấy cùng có một chuyến, theo thứ tự này thì `>` chọn Ba Đình còn `>=` chọn Cầu Giấy.

Quy tắc ưu tiên quận đứng trước giúp trưởng ca dự đoán kết quả theo thứ tự theo dõi và giúp bộ kiểm thử xác định một đáp án duy nhất.

## 6. Độ phức tạp

Gọi n là số chuyến và k là số quận theo dõi. Coi độ dài mã chuyến và tên quận có giới hạn.

| Thao tác | Thời gian | Lý do |
|---|---|---|
| Khởi tạo các nhóm | O(k) trung bình | Duyệt k tên quận. |
| `district in groups` | O(1) trung bình | Tra theo khóa của bảng băm. Trường hợp xấu nhất do va chạm có thể tốn O(k). |
| `district in districts` | O(k) xấu nhất | Tìm tuần tự trong list. Lặp lại cho n chuyến có thể cần tới n × k phép so sánh. |
| `group_by_district` | O(n + k) trung bình | Khởi tạo k nhóm rồi duyệt n chuyến một lần. |
| `busiest` | O(k + 1) | Xét tối đa k quận và nhóm Khác. Mỗi lần gọi `len` trên list tốn O(1). |

Kết quả gom nhóm cần O(n + k) bộ nhớ. Ngoài kết quả, hai hàm chỉ giữ một số biến tạm, tốn O(1) bộ nhớ phụ.

## 7. Thứ tự khóa

Python giữ thứ tự chèn khóa trong dict. Hàm tạo đủ các quận theo thứ tự `districts` trước khi duyệt `trips`. Chỉ khi gặp chuyến ngoài danh sách đầu tiên, hàm mới tạo khóa `"Khác"`. Các lần sau chỉ thêm mã vào list đã có. Vì thế `"Khác"` đứng cuối mà không cần sắp xếp và không xuất hiện nếu mọi chuyến đều thuộc quận theo dõi.

Trong mỗi nhóm, thứ tự đặt xe được giữ nguyên vì hàm đọc chuyến từ đầu đến cuối và dùng `append`.

## 8. Bộ dữ liệu thử

Để bảng gọn, các chữ A, B, C, D, E lần lượt đại diện cho Ba Đình, Cầu Giấy, Hai Bà Trưng, Long Biên và Gia Lâm. Ký hiệu `CX1@D` là cặp `("CX1", "Long Biên")`. Cột kết quả liệt kê các nhóm theo thứ tự khóa rồi ghi giá trị của `busiest`.

| Trường hợp | Quận theo dõi | Chuyến theo thứ tự đặt | Kết quả mong đợi | Sau khi sửa |
|---|---|---|---|---|
| Không có chuyến | A, B | `[]` | `{A: [], B: []}` → A | Đúng, chọn A |
| Mọi chuyến ở ngoài | A | CX1@D, CX2@E | `{A: [], Khác: [CX1, CX2]}` → Khác | Đúng, chọn Khác |
| Danh sách quận rỗng | `[]` | CX1@A | `{Khác: [CX1]}` → Khác | Đúng, chọn Khác |
| Hai quận bằng số chuyến | A, B | CX1@B, CX2@A | `{A: [CX2], B: [CX1]}` → A | Đúng, chọn A dù B có khách trước |
| Quận tên dài nhất có ít chuyến nhất | A, C | CX1@A, CX2@C, CX3@A | `{A: [CX1, CX3], C: [CX2]}` → A | Đúng, chọn A |

Kiểm tra thêm với cả hai đầu vào rỗng cho kết quả `{}` và `busiest({})` trả `None`.

Bộ kiểm thử gốc có 5 test. Trước khi sửa có 1 test đạt và 4 test lỗi. Sau khi sửa, cả 5 test đều đạt, gồm cả trường hợp 60.000 chuyến.
