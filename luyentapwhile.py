
i = 1#bai1
tich = 1

while i <= 10:
    tich *= i
    i += 1

print("Tich =", tich)
#bai2
n = int(input("Nhập n: "))
i = 1
gt = 1

while i <= n:
    gt *= i
    i += 1

print("Giai thua =", gt)
#bai3
n = int(input("Nhập n: "))

if n < 2:
    print("Khong phai so nguyen to")
else:
    i = 2
    check = True

    while i <= n // 2:
        if n % i == 0:
            check = False
            break
        i += 1

    if check:
        print("day la so nguyen to")
    else:
        print("Khong phai so nguyen to")
#bai4
n = int(input("Nhập n: "))
i = 1
tong = 0

while i < n:
    if i % 2 == 0:
        tong += i
    i += 1

print("Tong =", tong)