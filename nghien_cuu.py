"""So sánh duplicate_codes bằng sắp xếp và collections.Counter."""

from collections import Counter
import platform
import sys
from timeit import repeat

from cskh import duplicate_codes


def duplicate_codes_counter(orders):
    counts = Counter(order["code"] for order in orders)
    return sorted(code for code, count in counts.items() if count >= 2)


def main():
    orders = [
        {"code": f"DH{i % 150000:06d}", "buyer": "k", "status": "Đã giao"}
        for i in range(200000)
    ]

    sort_times = repeat(lambda: duplicate_codes(orders), number=1, repeat=5)
    counter_times = repeat(lambda: duplicate_codes_counter(orders), number=1, repeat=5)

    sort_result = duplicate_codes(orders)
    counter_result = duplicate_codes_counter(orders)

    print(f"Python: {sys.version.split()[0]}")
    print(f"Hệ điều hành: {platform.platform()}")
    print(f"Số đơn: {len(orders):,}")
    print("Số lần đo: 5; mỗi lần chạy một lượt trên toàn bộ dữ liệu")
    print(f"Sắp xếp bản sao: tốt nhất {min(sort_times):.6f} giây")
    print(f"Counter:          tốt nhất {min(counter_times):.6f} giây")
    print(f"Số mã trùng: {len(sort_result)}")
    print(f"Hai kết quả giống nhau và tăng dần: {sort_result == counter_result}")


if __name__ == "__main__":
    main()
