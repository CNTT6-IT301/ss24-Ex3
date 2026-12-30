"""Khung giờ đông chuyến của ứng dụng gọi xe Be: cửa sổ trượt k giờ, mỗi bước thêm một giờ và bỏ một giờ."""


def make_trips():
    """Có sẵn. Số chuyến xe mỗi giờ trong một ngày (phần tử đầu là giờ 0, phần tử cuối là giờ 23)."""
    return [40, 25, 15, 10, 20, 60, 180, 420, 510, 300, 220, 260, 340, 280, 210, 230, 310, 480, 510, 420, 300, 210, 130, 70]


def check_window(text, hours):
    """Có sẵn. Số giờ của khung là số nguyên từ 1 đến hours; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= hours:
        raise ValueError("Số giờ phải là số nguyên từ 1 đến %d" % hours)
    return int(t)


def window_sums(trips, k):
    """Tổng số chuyến của mọi khung k giờ liên tiếp (phần tử s là khung bắt đầu ở giờ s), tính bằng cửa sổ trượt. k không hợp lệ trả list rỗng."""
    so_gio = len(trips)
    # k không hợp lệ thì không có khung nào
    if k < 1 or k > so_gio:
        return []
    # tổng khung đầu tiên (giờ 0 đến giờ k - 1)
    tong = 0
    for i in range(k):
        tong = tong + trips[i]
    ket_qua = [tong]
    # mỗi bước: thêm giờ mới vào, bỏ giờ cũ ra
    for i in range(k, so_gio):
        tong = tong + trips[i] - trips[i - k]
        ket_qua.append(tong)
    return ket_qua


def busiest(trips, k):
    """Khung k giờ đông nhất: trả (giờ bắt đầu, tổng số chuyến); nhiều khung bằng nhau thì chọn khung SỚM nhất. Không có khung nào trả None."""
    sums = window_sums(trips, k)
    if len(sums) == 0:
        return None
    best = 0
    for s in range(1, len(sums)):
        # dùng > (không dùng >=) để khi bằng nhau vẫn giữ khung sớm hơn
        if sums[s] > sums[best]:
            best = s
    return (best, sums[best])


def quietest(trips, k):
    """Khung k giờ vắng nhất: trả (giờ bắt đầu, tổng số chuyến); bằng nhau thì chọn khung SỚM nhất. Không có khung nào trả None."""
    sums = window_sums(trips, k)
    if len(sums) == 0:
        return None
    best = 0
    for s in range(1, len(sums)):
        # dùng < (không dùng <=) để giữ khung sớm hơn khi bằng nhau
        if sums[s] < sums[best]:
            best = s
    return (best, sums[best])


def moving_average(trips, k):
    """Trung bình trượt k giờ: list số thực làm tròn 1 chữ số thập phân, mỗi phần tử ứng với một khung."""
    sums = window_sums(trips, k)
    ket_qua = []
    for tong in sums:
        ket_qua.append(round(tong / k, 1))
    return ket_qua
