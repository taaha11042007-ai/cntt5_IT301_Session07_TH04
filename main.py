"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError."""
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên") from None


def show_route(route):
    """Hiển thị các điểm dừng theo thứ tự."""
    if not route:
        print("Lộ trình hiện tại đang trống.")
        return

    stops = []
    for index, name in enumerate(route, start=1):
        stops.append(f"{index}. {name}")

    print(" -> ".join(stops))


def reorder_menu(route):
    """Hiển thị menu sắp xếp và thực hiện thao tác được chọn."""
    print("1. Đảo ngược toàn bộ lộ trình")
    print("2. Xoay lộ trình từ điểm dừng thứ k")

    choice = input("Chọn cách sắp lại: ").strip()

    if choice == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
    elif choice == "2":
        try:
            k = read_pos("Nhập vị trí k: ")
            swaps = rotate_route(route, k)
            print(f"Đã xoay ({swaps} lần đổi chỗ).")
        except ValueError as error:
            print(f"Lỗi: {error}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in thông báo tương ứng."""
    route = make_route()

    while True:
        show_menu()
        choice_text = input("Chọn chức năng: ").strip()

        try:
            choice = int(choice_text)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            show_route(route)

        elif choice == 2:
            try:
                pos = read_pos("Nhập vị trí cần chèn: ")
                name = input("Nhập tên điểm dừng: ")
                shifts = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == 3:
            try:
                pos = read_pos("Nhập vị trí cần xóa: ")
                name, shifts = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {shifts} điểm).")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == 4:
            reorder_menu(route)

        elif choice == 5:
            print("Chúc tài xế giao hàng thuận lợi!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()