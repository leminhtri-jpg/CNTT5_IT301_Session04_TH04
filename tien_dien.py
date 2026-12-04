"""Nghiệp vụ tính tiền điện bậc thang cho tổ dân phố."""

TIERS = [
    (50, 1893),
    (50, 1956),
    (100, 2271),
    (100, 2860),
    (100, 3197),
    (None, 3302),
]

SAMPLE_CUSTOMERS = [
    ["PE001", "Nguyễn Văn Hòa", 1200, 1430],
    ["PE002", "Trần Thị Lan", 880, 920],
    ["PE003", "Lê Minh Tâm", 5040, 5440],
    ["PE004", "Đỗ Khánh Vy", 300, 300],
]


def make_customers():
    """Có sẵn. Trả về bản sao danh sách hộ mẫu."""
    return [c[:] for c in SAMPLE_CUSTOMERS]


def money(amount):
    """Có sẵn. 505350 -> "505.350đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def usage(customer):
    """Có sẵn. Số kWh tiêu thụ của một hộ."""
    return customer[3] - customer[2]


def _tier_charge(kwh, tier):
    limit, price = tier
    used = kwh if limit is None else min(kwh, limit)
    return used, used * price


def bill(kwh, tiers):
    """Tính tiền của lượng điện còn lại theo các bậc còn lại."""
    if kwh <= 0 or not tiers:
        return 0

    used, charge = _tier_charge(kwh, tiers[0])
    return charge + bill(kwh - used, tiers[1:])


def breakdown(kwh, tiers, level=1):
    """Trả về các dòng (bậc, kWh, tiền) theo thứ tự tăng dần của bậc."""
    if kwh <= 0 or not tiers:
        return []

    used, charge = _tier_charge(kwh, tiers[0])
    return [(level, used, charge)] + breakdown(kwh - used, tiers[1:], level + 1)


def total_bill(customers, tiers):
    """Chia đôi danh sách hộ để giới hạn độ sâu đệ quy."""
    if not customers:
        return 0
    if len(customers) == 1:
        return bill(usage(customers[0]), tiers)

    mid = len(customers) // 2
    return total_bill(customers[:mid], tiers) + total_bill(customers[mid:], tiers)


def top_user(customers):
    """Trả về hộ đầu tiên có mức tiêu thụ cao nhất."""
    if not customers:
        return None
    if len(customers) == 1:
        return customers[0]

    mid = len(customers) // 2
    left = top_user(customers[:mid])
    right = top_user(customers[mid:])

    # Khi bằng nhau, hộ ở nửa trái đứng trước trong danh sách ban đầu.
    return left if usage(left) >= usage(right) else right


def find_customer(customers, code):
    code = code.strip().upper()
    for customer in customers:
        if customer[0] == code:
            return customer
    raise ValueError(f"Không có khách hàng {code}")


def update_reading(customers, code, reading_text):
    customer = find_customer(customers, code)
    text = reading_text.strip()

    if not text.isdecimal():
        raise ValueError("Chỉ số phải là số nguyên không âm")
    try:
        new_reading = int(text)
    except ValueError:
        raise ValueError("Chỉ số phải là số nguyên không âm") from None

    old_reading = customer[2]
    if new_reading < old_reading:
        raise ValueError(f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({old_reading})")

    # Chỉ ghi sau khi đã kiểm tra mã và chỉ số.
    customer[3] = new_reading
    return customer