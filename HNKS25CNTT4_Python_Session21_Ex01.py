import logging
from pathlib import Path

balance = 0


class InvalidAmountError(Exception):
    """Lỗi số tiền không hợp lệ."""


class InsufficientBalanceError(Exception):
    """Lỗi số dư không đủ."""


def money_input(message):
    """
    Nhận và kiểm tra số tiền từ người dùng.

    Args:
        message (str): Thông báo hiển thị khi nhập dữ liệu.

    Returns:
        int: Số tiền hợp lệ lớn hơn 0.
    """

    while True:
        try:
            amount = int(input(message).strip())

            if amount <= 0:
                raise InvalidAmountError
            return amount

        except ValueError:
            print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error("ValueError: Invalid numeric input for deposit.")

        except InvalidAmountError:
            print("\nLỗi: Số tiền giao dịch phải lớn hơn 0.")
            logging.error(f"InvalidAmountError: Attempted to process {amount} VND.")
    

def deposit_money():
    """
    Thực hiện nạp tiền vào ví.

    Input:
        Người dùng nhập số tiền cần nạp.

    Output:
        Cập nhật số dư ví.
        Hiển thị kết quả nạp tiền.
        Ghi log giao dịch.

    Returns:
        None
    """

    global balance
    print("\n--- NẠP TIỀN VÀO VÍ ---")
    amount = money_input("Nhập số tiền cần nạp: ")
    balance += amount
    print(f"\nNạp tiền thành công: +{amount:,} VND")
    print(f"Số dư hiện tại: {balance:,} VND")
    logging.info(f"Deposit successful: +{amount} VND. Current Balance: {balance}")


def transfer_money():
    """
    Thực hiện chuyển tiền.

    Input:
        - Số điện thoại người nhận.
        - Số tiền cần chuyển.

    Output:
        - Trừ tiền khỏi số dư nếu giao dịch thành công.
        - Hiển thị kết quả giao dịch.
        - Ghi log INFO, WARNING hoặc ERROR.

    Returns:
        None
    """

    global balance
    print("\n--- CHUYỂN TIỀN ---")
    while True:
        phone = input("Nhập số điện thoại người nhận: ").strip()

        if len(phone) != 10 or not phone.isdigit():
            print("\nLỗi: Số điện thoại phải gồm 10 chữ số.")
            continue
        break

    amount = money_input("Nhập số tiền cần chuyển: ")

    try:
        if amount > balance:
            raise InsufficientBalanceError

    except InsufficientBalanceError:
        print("\nGiao dịch thất bại: Số dư của bạn không đủ.")
        print(f"Số dư hiện tại: {balance:,} VND")
        logging.error(f"InsufficientBalanceError: Attempted to transfer {amount} VND with balance {balance} VND.")
        return
    
    balance -= amount
    print(f"\nChuyển tiền thành công tới số điện thoại {phone}.") 
    print(f"Số tiền đã chuyển: {amount:,} VND")
    print(f"Số dư còn lại: {balance:,} VND")
    logging.info(f"Transfer successful: -{amount} VND to {phone}. Current Balance: {balance}")


def read_logs():
    """
    Hiển thị 5 sự kiện gần nhất từ file log.

    Input:
        Không có.

    Output:
        In 5 dòng log gần nhất ra màn hình.

    Returns:
        None
    """

    log_file = Path(__file__).parent / ("momo_transactions.log")

    if not log_file.exists():
        print("\nChưa có lịch sử giao dịch nào trong hệ thống.")
        return

    with open(log_file, "r", encoding="utf-8") as file:
        logs = file.readlines()

    if not logs:
        print("\nChưa có lịch sử giao dịch nào trong hệ thống.")
        return

    print("--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
    for index, log in enumerate(logs[-5:], start=1):
        print(f"{index}. {log.strip()}")


def show_balance():

    """
    Hiển thị số dư hiện tại của ví.

    Input:
        Không có.

    Output:
        In số dư hiện tại ra màn hình.
        Ghi log kiểm tra số dư.

    Returns:
        None
    """

    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {balance:,} VND")
    logging.info(f"Balance checked. Current Balance: {balance}")


def main():
    """
    Điều khiển luồng hoạt động của chương trình.

    Input:
        Lựa chọn chức năng từ menu.

    Output:
        Gọi các chức năng tương ứng theo lựa chọn.

    Returns:
        None
    """

    file_log_path = Path(__file__).parent / "momo_transactions.log"

    logging.basicConfig(
        filename=file_log_path,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )

    while True:
        choice = input('''
========== VÍ MOMO GIẢ LẬP ==========
1. Nạp tiền vào ví
2. Chuyển tiền
3. Xem lịch sử hệ thống
4. Xem số dư tài khoản
5. Thoát chương trình 
===============================================
Chọn chức năng (1-5): ''').strip()
        
        match choice:
            case "1":
                deposit_money()

            case "2":
                transfer_money()

            case "3":
                read_logs()

            case "4":
                show_balance()

            case "5":
                print("Cảm ơn bạn đã sử dụng dịch vụ")
                logging.info("System shutdown")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1-5")

if __name__ == "__main__":
    main()