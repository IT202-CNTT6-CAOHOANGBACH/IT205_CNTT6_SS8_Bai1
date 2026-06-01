# ==========================================
# [BTTH] Hệ thống kiểm duyệt nội dung TikTok
# ==========================================

import re

# Dữ liệu video hiện tại
username = ""
title = ""
description = ""
hashtags = []


def normalize_username(name):
    name = name.strip().lower()

    if not name.startswith("@"):
        name = "@" + name

    return name


def is_valid_hashtag(hashtag):
    hashtag = hashtag.strip()

    if hashtag == "":
        return False, "Hashtag không được rỗng"

    if not hashtag.startswith("#"):
        return False, "Hashtag phải bắt đầu bằng ký tự #"

    if len(hashtag) < 2:
        return False, "Hashtag phải có ít nhất 2 ký tự"

    if " " in hashtag:
        return False, "Hashtag không được chứa khoảng trắng"

    if not re.match(r"^#[A-Za-z0-9_]+$", hashtag):
        return False, "Hashtag chỉ được chứa chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #"

    return True, "Hashtag hợp lệ"


def input_and_report():
    global username, title, description, hashtags

    username = input("Nhập tên tài khoản: ")

    if username.strip() == "":
        print("Tên tài khoản không được rỗng")
        return

    title = input("Nhập tiêu đề video: ")
    description = input("Nhập mô tả video: ")

    if description.strip() == "":
        print("Mô tả video không được rỗng")
        return

    hashtag_input = input(
        "Nhập danh sách hashtag (cách nhau bởi dấu phẩy): "
    )

    # Chuẩn hóa hashtag
    hashtags = [
        tag.strip()
        for tag in hashtag_input.split(",")
        if tag.strip() != ""
    ]

    # Chuẩn hóa dữ liệu
    clean_username = username.strip()
    clean_title = title.strip().title()
    clean_description = description.strip()

    # Thống kê mô tả
    description_length = len(clean_description)
    word_count = len(clean_description.split())

    print("\n===== BÁO CÁO THỐNG KÊ =====")
    print("Tên tài khoản:", clean_username)
    print("Tiêu đề:", clean_title)
    print("Mô tả:", clean_description)
    print("Độ dài mô tả:", description_length)
    print("Số lượng từ trong mô tả:", word_count)
    print("Danh sách hashtag:", ", ".join(hashtags))
    print("Số lượng hashtag:", len(hashtags))
    print("Mô tả chữ thường:", clean_description.lower())
    print("Mô tả chữ hoa:", clean_description.upper())


def standardize_account():
    global username

    account_name = input("Nhập tên tài khoản: ")

    if account_name.strip() == "":
        print("Tên tài khoản không được rỗng")
        return

    print("Tên tài khoản ban đầu:", account_name)
    print(
        "Tên tài khoản sau chuẩn hóa:",
        normalize_username(account_name)
    )


def check_hashtag():
    global hashtags

    hashtag = input("Nhập hashtag cần kiểm tra: ")

    valid, message = is_valid_hashtag(hashtag)

    if valid:
        print("Hashtag hợp lệ")

        hashtags.append(hashtag.strip())

        print("Đã thêm hashtag vào danh sách hiện tại.")
        print("Danh sách hashtag:", ", ".join(hashtags))
    else:
        print(message)


def search_and_replace():
    global description

    if description.strip() == "":
        print("Chưa có mô tả video để xử lý.")
        return

    keyword = input("Nhập từ khóa cần tìm: ")
    new_keyword = input("Nhập từ khóa thay thế: ")

    count = description.count(keyword)

    if count > 0:
        description = description.replace(
            keyword,
            new_keyword
        )

        print("Mô tả sau khi thay thế:")
        print(description)

        print(
            f"Số lần từ khóa '{keyword}' xuất hiện: {count}"
        )
    else:
        print("Không tìm thấy từ khóa trong mô tả video.")


def show_menu():
    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả video")
    print("5. Thoát chương trình")
    print("===========================")


while True:
    show_menu()

    choice = input("Chọn chức năng (1-5): ")

    # Bẫy 4: Không phải số nguyên
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
        continue

    choice = int(choice)

    # Bẫy 3: Ngoài phạm vi menu
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
        continue

    if choice == 1:
        input_and_report()

    elif choice == 2:
        standardize_account()

    elif choice == 3:
        check_hashtag()

    elif choice == 4:
        search_and_replace()

    elif choice == 5:
        print("Thoát chương trình")
        break