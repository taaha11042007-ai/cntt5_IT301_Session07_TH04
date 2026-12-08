"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos và trả về số điểm phải dịch sang phải."""
    length = len(route)

    if pos < 1 or pos > length + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {length + 1}")

    clean_name = check_name(name)
    route.append("")

    shifts = 0
    for index in range(len(route) - 1, pos - 1, -1):
        route[index] = route[index - 1]
        shifts += 1

    route[pos - 1] = clean_name
    return shifts


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos và trả về tên điểm đã xóa cùng số điểm phải dịch sang trái."""
    length = len(route)

    if pos < 1 or pos > length:
        raise ValueError(f"Vị trí phải từ 1 đến {length}")

    removed_name = route[pos - 1]
    shifts = 0

    for index in range(pos - 1, length - 1):
        route[index] = route[index + 1]
        shifts += 1

    route.pop()
    return removed_name, shifts


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] tại chỗ bằng hai chỉ số và trả về số lần đổi chỗ."""
    swaps = 0

    while i < j:
        route[i], route[j] = route[j], route[i]
        i += 1
        j -= 1
        swaps += 1

    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ và trả về số lần đổi chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k bằng ba lần đảo tại chỗ."""
    length = len(route)

    if k < 1 or k > length:
        raise ValueError(f"Vị trí phải từ 1 đến {length}")

    swaps = 0
    swaps += reverse_range(route, 0, k - 2)
    swaps += reverse_range(route, k - 1, length - 1)
    swaps += reverse_range(route, 0, length - 1)

    return swaps