def format_money(amount):
    # Xử lý số âm trước khi đệ quy để tránh lỗi chia nguyên và lặp vô hạn
    if amount < 0:
        return "-" + format_money(-amount)

    # Trường hợp cơ sở: số dưới 1000 không cần dấu chấm ngăn cách
    if amount < 1000:
        return str(amount)

    # Phần ghép: định dạng phần đầu rồi nối dấu chấm với 3 chữ số cuối (đệm 0 cho đủ 3 chữ số)
    head = format_money(amount // 1000)
    last_three = str(amount % 1000).zfill(3)
    return head + "." + last_three


def receipt_line(name, amount):
    clean_name = " ".join(name.split())
    if not clean_name:
        clean_name = "Không rõ người nhận"
    return f"Chuyển tiền cho {clean_name}: {format_money(amount)}đ"


if __name__ == "__main__":
    for value in (0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000, -1500000):
        print(format_money(value))
    print(receipt_line("  Nguyễn   Văn An ", 1005000))
    print(receipt_line("   ", 20000))