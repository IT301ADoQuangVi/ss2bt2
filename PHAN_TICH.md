# Phân tích và thiết kế: công cụ tra cứu cho chăm sóc khách hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `find_order` | `orders`: list các dict đơn hàng; `code`: chuỗi mã đơn | Tuple `(vị trí, số đơn đã xét)`, vị trí tính từ 1 | Không tìm thấy: `(None, len(orders))`; mã đầu vào được chuẩn hóa chữ hoa để so sánh không phân biệt hoa thường |
| `count_status` | `orders`: list các dict; `status`: chuỗi trạng thái | Số đơn có trạng thái trùng khớp, không phân biệt hoa thường | Không có đơn phù hợp trả về `0`; chuẩn hóa bằng `casefold()` |
| `orders_of` | `orders`: list các dict; `buyer`: chuỗi mã khách | List mã đơn của khách, giữ nguyên thứ tự ban đầu | Khách không có đơn trả về `[]`; so sánh mã khách không phân biệt hoa thường |
| `duplicate_codes` | `orders`: list các dict có trường `code` | List mã xuất hiện ít nhất hai lần, tăng dần, mỗi mã một lần | List rỗng hoặc không có mã trùng trả về `[]`; mã xuất hiện từ ba lần vẫn chỉ được thêm một lần |
| `handle` | `orders`: list đơn; `line`: chuỗi lệnh | Một chuỗi thông báo tương ứng `TIM`, `DEM`, `KHACH` hoặc `TRUNG` | Dòng trống, thiếu đối số, lệnh lạ và kết quả rỗng đều có thông báo riêng theo đề |

## 2. Cách làm, trường hợp tốt nhất và xấu nhất của từng hàm

- **`find_order`**: duyệt lần lượt từ đầu danh sách, tăng biến đếm sau mỗi đơn và dừng ngay khi thấy mã cần tìm. Tốt nhất là mã nằm ở vị trí đầu tiên, chỉ xét 1 đơn. Xấu nhất là mã ở cuối hoặc không tồn tại, phải xét toàn bộ `n` đơn.
- **`count_status`**: duyệt hết danh sách, dùng `casefold()` để so sánh trạng thái không phân biệt hoa thường, tăng bộ đếm khi khớp. Dù không có kết quả hay tất cả đều khớp, vẫn phải kiểm tra mọi đơn.
- **`orders_of`**: duyệt hết danh sách, thêm mã đơn vào list kết quả nếu mã khách khớp. Phải duyệt hết để không bỏ sót đơn nằm phía sau. Trường hợp tốt nhất không có đơn phù hợp; xấu nhất mọi đơn đều thuộc khách đó.
- **`duplicate_codes`**: tạo list mã đơn mới rồi sắp xếp list này. Duyệt list đã sắp xếp, hai mã trùng nhau sẽ đứng cạnh nhau. Chỉ thêm mã khi nó khác mã trùng cuối cùng đã thêm, nhờ vậy mã xuất hiện nhiều lần chỉ được ghi một lần. Chi phí sắp xếp là `O(n log n)`; nếu dữ liệu vốn đã có thứ tự, một số thuật toán sắp xếp có thể chạy nhanh hơn.

## 3. `duplicate_codes`: so sánh hai cách, mã giả

**Cách 1: so từng cặp.** Với mỗi mã, so sánh với các mã còn lại để tìm lần xuất hiện khác. Cách này có thể cần khoảng `n(n-1)/2` phép so sánh, tức `O(n²)`. Với 200.000 đơn, số cặp cần xét xấp xỉ 20 tỷ, không phù hợp yêu cầu 3 giây.

**Cách 2: sắp xếp bản sao.** Sao chép các mã sang list mới, sắp xếp rồi chỉ cần duyệt một lượt. Tổng thời gian `O(n log n)`, bộ nhớ phụ `O(n)`. Chọn cách này vì nhanh hơn rất nhiều so với so từng cặp, không cần `set`, `dict` hay `collections`, đồng thời không làm thay đổi list đơn hàng gốc.

Mã giả:

```text
codes = danh sách mới chứa code của từng đơn
sắp xếp codes tăng dần
duplicates = danh sách rỗng
cho i từ 1 đến độ dài codes - 1:
    nếu codes[i] bằng codes[i - 1]:
        nếu duplicates rỗng hoặc phần tử cuối duplicates khác codes[i]:
            thêm codes[i] vào duplicates
trả về duplicates
```

Điều kiện `duplicates rỗng hoặc phần tử cuối khác mã hiện tại` bảo đảm một mã dù xuất hiện 2, 3 hay nhiều lần cũng chỉ được thêm đúng một lần.

## 4. Độ phức tạp

Gọi `n` là số đơn hàng, `k` là số đơn được trả về bởi `orders_of`.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `find_order` | Tốt nhất `O(1)`, xấu nhất `O(n)` | `O(1)` |
| `count_status` | `O(n)` | `O(1)` |
| `orders_of` | `O(n)` | `O(k)` cho list kết quả, tối đa `O(n)` |
| `duplicate_codes` | `O(n log n)` | `O(n)` cho list mã sao chép và kết quả |

## Nghiên cứu mở rộng

### `dict` và `collections.Counter`

`dict` lưu dữ liệu theo cặp khóa - giá trị. Python tính mã băm (hash) từ khóa để xác định vị trí lưu trữ, vì vậy việc tra cứu thường có độ phức tạp trung bình `O(1)`, không cần lần lượt so sánh với toàn bộ phần tử. Khi có va chạm mã băm, Python vẫn cần xử lý để tìm đúng khóa; do đó `O(1)` là mức trung bình, không phải cam kết cho mọi tình huống.

`collections.Counter` là một kiểu dữ liệu thuộc thư viện chuẩn `collections`, dùng để đếm số lần xuất hiện của các phần tử trong một iterable. Có thể dùng `Counter(code_list)` để nhận số lần xuất hiện của từng mã, rồi lấy những mã có số đếm từ 2 trở lên.

### So sánh với 200.000 đơn

Tệp `nghien_cuu.py` tạo cùng một bộ dữ liệu 200.000 đơn và đo hai hàm bằng `timeit`. Kết quả thời gian phụ thuộc máy, phiên bản Python và tải hệ thống. Số liệu dưới đây là một lần đo mẫu trên môi trường Linux, Python 3.13.5 của môi trường kiểm thử; khi nộp bài, nên chạy lại trên máy của mình và ghi cấu hình thực tế.

| Cách làm | Thời gian tốt nhất trong 5 lần đo |
|---|---:|
| Sắp xếp bản sao | 0,022991 giây |
| `Counter` và sắp xếp mã trùng | 0,024047 giây |

**Phiên bản Python và máy đo:** Python 3.13.5; Linux x86_64 (glibc 2.41), môi trường kiểm thử của bài. Máy đo của người nộp bài có thể cho kết quả khác.

**Thứ tự kết quả khi dùng Counter:** `Counter` giữ thứ tự phần tử được gặp lần đầu khi duyệt đầu vào, không tự động sắp xếp theo mã. Muốn kết quả tăng dần như yêu cầu, cần gọi `sorted()` trên các mã có số đếm từ 2 trở lên.

**Nguồn đã đọc:**

1. Python documentation, `dict`: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
2. Python documentation, `collections.Counter`: https://docs.python.org/3/library/collections.html#collections.Counter
3. Python documentation, `timeit`: https://docs.python.org/3/library/timeit.html
