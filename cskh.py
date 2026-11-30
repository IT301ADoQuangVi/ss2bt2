"""Công cụ tra cứu bằng dòng lệnh cho bộ phận chăm sóc khách hàng của Shopee."""


def find_order(orders, code):
    target = code.upper()
    checked = 0
    for index, order in enumerate(orders, start=1):
        checked += 1
        if order["code"].upper() == target:
            return index, checked
    return None, checked


def count_status(orders, status):
    target = status.casefold()
    count = 0
    for order in orders:
        if order["status"].casefold() == target:
            count += 1
    return count


def orders_of(orders, buyer):
    target = buyer.casefold()
    result = []
    for order in orders:
        if order["buyer"].casefold() == target:
            result.append(order["code"])
    return result


def duplicate_codes(orders):
    codes = sorted(order["code"] for order in orders)
    duplicates = []
    for index in range(1, len(codes)):
        if codes[index] == codes[index - 1]:
            if not duplicates or duplicates[-1] != codes[index]:
                duplicates.append(codes[index])
    return duplicates


def handle(orders, line):
    parts = line.split()
    if not parts:
        return "Chưa nhập lệnh."

    command = parts[0].upper()

    if command == "TIM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: TIM <mã đơn>"
        code = parts[1].upper()
        position, checked = find_order(orders, code)
        if position is None:
            return f"Không tìm thấy {code} (đã xét {checked} đơn)."
        status = orders[position - 1]["status"]
        return f"Đơn {code}: {status} (vị trí {position}, đã xét {checked} đơn)."

    if command == "DEM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: DEM <trạng thái>"
        status = " ".join(parts[1:]).casefold()
        return f'Có {count_status(orders, status)} đơn "{status}".'

    if command == "KHACH":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: KHACH <mã khách>"
        buyer = parts[1].casefold()
        codes = orders_of(orders, buyer)
        if not codes:
            return f"Khách {buyer} chưa có đơn."
        return f"Khách {buyer} có {len(codes)} đơn: {', '.join(codes)}."

    if command == "TRUNG":
        codes = duplicate_codes(orders)
        if not codes:
            return "Không có mã đơn trùng."
        return f"Có {len(codes)} mã đơn trùng: {', '.join(codes)}."

    return f"Lệnh không hợp lệ: {command}"


if __name__ == "__main__":
    orders = [
        {"code": "DH1001", "buyer": "an.nguyen", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1003", "buyer": "an.nguyen", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "buyer": "chi.le", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1005", "buyer": "an.nguyen", "status": "Đã hủy"},
    ]
    for line in ["TIM dh1004", "TIM DH9999", "  dem   đang giao ", "KHACH An.Nguyen", "KHACH dung.pham",
                 "TRUNG", "TIM", "XOA DH1001", ""]:
        print(">", line)
        print(handle(orders, line))
