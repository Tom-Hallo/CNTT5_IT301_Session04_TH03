from van_don import (
    clean,
    luhn_sum,
    calculate_check_digit,
    check_code,
    make_parcels,
    receive_parcel,
    invalid_codes,
    validate_batch
)


def run_tests():
    tests = []

    tests.append(("Chuẩn hóa mã", clean("jt 8402-1937-52") == "JT8402193752"))
    tests.append(("Tính tổng Luhn", luhn_sum("8402193752", False) == 40))
    tests.append(("Tính chữ số kiểm tra", calculate_check_digit("840219375") == "2"))
    tests.append(("Kiểm tra mã đúng", check_code("JT8402193752")))
    tests.append(("Kiểm tra mã sai", not check_code("JT8402193753")))

    parcels = make_parcels()
    count_before = len(parcels)
    success, message = receive_parcel(parcels, "JT1111111116", "Pham Van D")
    tests.append(("Nhận mã mới", success and len(parcels) == count_before + 1))

    success, message = receive_parcel(parcels, "JT8402193752", "Nguoi nhan")
    tests.append(("Không nhận mã trùng", not success))

    tests.append(("Tìm mã sai theo thứ tự", invalid_codes("JT8402193753, JT8402193752") == ["JT8402193753"]))
    batch_message, invalid = validate_batch("JT8402193752,JT8402193753")
    tests.append(("Kiểm tra lô mã", "Hợp lệ 1/2 mã." in batch_message and len(invalid) == 1))

    passed = 0
    for name, result in tests:
        if result:
            print("[ĐẠT] " + name)
            passed += 1
        else:
            print("[LỖI] " + name)

    print("Kết quả: " + str(passed) + "/" + str(len(tests)) + " kiểm tra đạt.")
    return passed == len(tests)


if __name__ == "__main__":
    run_tests()
