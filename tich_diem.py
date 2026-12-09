"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau.
Các hàm tính toán viết bằng đệ quy, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """120000 -> 120.000đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm của các hóa đơn bằng đệ quy."""
    if len(bills) == 0:
        return 0

    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm hóa đơn có số tiền lớn hơn hoặc bằng ngưỡng."""
    if len(bills) == 0:
        return 0

    if bills[0] >= threshold:
        return 1 + count_big(bills[1:], threshold)

    return count_big(bills[1:], threshold)


def largest(bills):
    """Tìm hóa đơn lớn nhất bằng đệ quy."""
    if len(bills) == 0:
        return None

    if len(bills) == 1:
        return bills[0]

    largest_rest = largest(bills[1:])

    if bills[0] > largest_rest:
        return bills[0]

    return largest_rest


def add_bill(bills, amount_text):
    """Thêm hóa đơn hợp lệ vào cuối lịch sử."""
    try:
        amount = int(amount_text)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")

    if str(amount) != amount_text.strip() or amount < 1000 or amount > 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")

    bills.append(amount)
    return amount


def tier(points):
    """Xác định hạng thẻ theo tổng điểm."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
