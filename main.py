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
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    value = input(prompt)

    try:
        return int(value)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")

def show_route(route):
    """Hiển thị các điểm dừng theo thứ tự."""
    if not route:
        print("Lộ trình chưa có điểm dừng.")
        return

    for i in range(len(route)):
        if i > 0:
            print(" -> ", end="")

        print(f"{i + 1}. {route[i]}", end="")

    print()

def rearrange_menu(route):
    """Menu phụ sắp lại lộ trình."""
    print("\n===== SẮP LẠI LỘ TRÌNH =====")
    print("1. Đảo ngược lộ trình")
    print("2. Bắt đầu từ điểm thứ k")

    choice = input("Chọn chức năng (1-2): ").strip()

    match choice:
        case "1":
            swaps = reverse_route(route)
            print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")

        case "2":
            try:
                k = read_pos("Bắt đầu từ điểm thứ: ")
                swaps = rotate_route(route, k)
                print(f"Đã xoay ({swaps} lần đổi chỗ).")
            except ValueError as error:
                print(f"Lỗi: {error}")

        case _:
            print("Lựa chọn không hợp lệ.")

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_route(route)

            case "2":
                try:
                    pos = read_pos("Vị trí chèn: ")
                    name = input("Tên điểm dừng: ")

                    shifts = insert_stop(route, pos, name)

                    print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                try:
                    pos = read_pos("Vị trí xóa: ")

                    name, shifts = remove_stop(route, pos)

                    print(f"Đã xóa {name} (dịch {shifts} điểm).")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                rearrange_menu(route)

            case "5":
                print("Chúc tài xế giao hàng thuận lợi!")
                break

            case "":
                print("Lựa chọn không hợp lệ.")

            case _:
                if choice.isdigit():
                    print("Lựa chọn không hợp lệ.")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
