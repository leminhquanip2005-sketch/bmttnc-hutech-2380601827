import re


def tinh_tong_so_nguyen(s):
    matches = re.findall(r"-?\d+", s)
    tong_duong = 0
    tong_am = 0

    for token in matches:
        num = int(token)
        if num > 0:
            tong_duong += num
        elif num < 0:
            tong_am += num

    return tong_duong, tong_am


chuoi = input("Nhap chuoi: ")
duong, am = tinh_tong_so_nguyen(chuoi)
print(f"Gia tri duong: {duong}. Gia tri am: {am}.")