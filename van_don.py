def clean(text):
    text = str(text).upper()

    def clean_part(index):
        if index >= len(text):
            return ""
        char = text[index]
        if char == " " or char == "-":
            return clean_part(index + 1)
        return char + clean_part(index + 1)

    return clean_part(0)


def luhn_sum(text, double=False):
    text = str(text)

    if text == "":
        return 0

    digit = int(text[-1])
    if double:
        digit = digit * 2
        if digit > 9:
            digit = digit - 9

    return digit + luhn_sum(text[:-1], not double)


def calculate_check_digit(first_nine):
    digits = clean(first_nine)

    if len(digits) != 9 or not digits.isdigit():
        return None

    total = luhn_sum(digits, True)
    return str((10 - total % 10) % 10)


def check_code(code):
    normalized = clean(code)

    if len(normalized) != 12:
        return False

    if normalized[:2] != "JT":
        return False

    digits = normalized[2:]
    if not digits.isdigit():
        return False

    return luhn_sum(digits, False) % 10 == 0


def make_parcels():
    return [
        {"code": "JT8402193752", "recipient": "Nguyen Van An"},
        {"code": "JT1234567897", "recipient": "Tran Thi Binh"},
        {"code": "JT9876543217", "recipient": "Le Van Cuong"}
    ]


def receive_parcel(parcels, code, recipient):
    normalized = clean(code)

    if recipient is None or str(recipient).strip() == "":
        return False, "Thiếu tên người nhận."

    if not check_code(normalized):
        return False, "Mã vận đơn không hợp lệ."

    for parcel in parcels:
        if clean(parcel["code"]) == normalized:
            return False, "Mã vận đơn đã tồn tại."

    parcels.append({
        "code": normalized,
        "recipient": str(recipient).strip()
    })
    return True, "Nhận bưu kiện thành công."


def invalid_codes(codes):
    if isinstance(codes, str):
        code_list = codes.split(",")
    else:
        code_list = codes

    def check_items(items):
        if len(items) == 0:
            return []

        current = clean(items[0])
        result = []
        if current != "" and not check_code(current):
             result.append(current)

        return result + check_items(items[1:])

    return check_items(code_list)


def validate_batch(codes):
    if codes is None or str(codes).strip() == "":
        return "Không có mã vận đơn.", []

    code_list = str(codes).split(",")
    invalid = invalid_codes(code_list)
    valid_count = len(code_list) - len(invalid)

    message = "Hợp lệ " + str(valid_count) + "/" + str(len(code_list)) + " mã."
    if invalid:
        message += "\nMã sai: " + ", ".join(invalid)

    return message, invalid


def calculate_code(first_nine):
    digit = calculate_check_digit(first_nine)
    if digit is None:
        return None
    return "JT" + clean(first_nine) + digit
