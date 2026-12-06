from van_don import (
    make_parcels,
    clean,
    check_code,
    calculate_check_digit,
    receive_parcel,
    validate_batch
)


def show_parcels(parcels):
    if len(parcels) == 0:
        print("Chưa có bưu kiện nào.")
        return

    print("Danh sách bưu kiện đã nhận:")
    for index, parcel in enumerate(parcels, 1):
        print(str(index) + ". " + parcel["code"] + " - " + parcel["recipient"])


def menu_check_code():
    print("\n1. Kiểm tra mã vận đơn")
    print("2. Tính số kiểm tra từ 9 chữ số đầu")
    choice = input("Chọn: ").strip()

    if choice == "1":
        code = input("Nhập mã vận đơn: ")
        if check_code(code):
            print("Mã vận đơn hợp lệ.")
        else:
            print("Mã vận đơn không hợp lệ.")
    elif choice == "2":
        digits = input("Nhập 9 chữ số đầu: ")
        result = calculate_check_digit(digits)
        if result is None:
            print("Dữ liệu không hợp lệ. Vui lòng nhập đúng 9 chữ số.")
        else:
            print("Số kiểm tra: " + result)
            print("Mã vận đơn: JT" + clean(digits) + result)
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    parcels = make_parcels()

    while True:
        print("\n===== J&T EXPRESS =====")
        print("1. Kiểm tra mã vận đơn")
        print("2. Nhận bưu kiện")
        print("3. Kiểm tra danh sách mã đối tác")
        print("4. Xem bưu kiện đã nhận")
        print("5. Thoát")

        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            menu_check_code()
        elif choice == "2":
            code = input("Nhập mã vận đơn: ")
            recipient = input("Nhập tên người nhận: ")
            success, message = receive_parcel(parcels, code, recipient)
            print(message)
        elif choice == "3":
            codes = input("Nhập các mã vận đơn, cách nhau bởi dấu phẩy: ")
            message, invalid = validate_batch(codes)
            print(message)
        elif choice == "4":
            show_parcels(parcels)
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
