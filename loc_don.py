
"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """Có sẵn. True nếu trạng thái là đã hủy."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    """Xóa tại chỗ mọi đơn đã hủy, giữ thứ tự và trả về số đơn đã xóa."""
    read = 0
    write = 0
    total = len(orders)

    # Duyệt mỗi đơn một lần, chỉ ghi đè lên vị trí đã đọc qua
    while read < total:
        if not is_cancelled(orders[read][1]):
            orders[write] = orders[read]
            write += 1
        read += 1

    # Xóa phần tử thừa ở cuối list, không tạo list mới
    removed = total - write
    del orders[write:]

    return removed


def keep_last(orders, k):
    """Chỉ giữ k đơn mới nhất tại chỗ, theo đúng thứ tự."""
    total = len(orders)

    # Xử lý k bằng 0, số âm hoặc lớn hơn số phần tử
    k = max(0, min(k, total))

    removed = total - k
    start = removed

    # Dời k đơn cuối lên đầu theo chiều từ trái sang phải
    # Vị trí đích luôn nhỏ hơn hoặc bằng vị trí nguồn
    for i in range(k):
        orders[i] = orders[start + i]

    # Xóa phần dư ở cuối list
    del orders[k:]

    return removed


def cleanup_message(orders, k):
    """Dọn đơn đã hủy rồi giữ k đơn mới nhất."""
    cancelled = remove_cancelled(orders)
    old = keep_last(orders, k)

    return f"Đã xóa {cancelled} đơn hủy, bỏ {old} đơn cũ, còn {len(orders)} đơn."


if __name__ == "__main__":
    orders = [
        ("GF1", "DONE"),
        ("GF2", "CANCELLED"),
        ("GF3", " cancelled "),
        ("GF4", "DONE"),
        ("GF5", "PENDING"),
        ("GF6", "Cancelled"),
        ("GF7", "DONE")
    ]

    same = orders

    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)

    big = [
        (f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE")
        for k in range(200000)
    ]

    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])
