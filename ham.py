def tong_2_so(a, b):
    return a + b
def tong_nhieu_so(*args):
    return sum(args)
def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
def tim_so_nguyen_to(a, b):
    ds = []
    for i in range(a, b + 1):
        if la_so_nguyen_to(i):
            ds.append(i)
    return ds
def la_so_hoan_hao(n):
    if n <= 0:
        return False
    tong = 0
    for i in range(1, n):
        if n % i == 0:
            tong += i
    return tong == n
def tim_so_hoan_hao(a, b):
    ds = []
    for i in range(a, b + 1):
        if la_so_hoan_hao(i):
            ds.append(i)
    return ds
def menu():
    while True:
        print("\n===== MENU =====")
        print("1. Tinh tong 2 so")
        print("2. Tinh tong nhieu so")
        print("3. Kiem tra so nguyen to")
        print("4. Tim so nguyen to trong khoang [a,b]")
        print("5. Kiem tra so hoan hao")
        print("6. Tim so hoan hao trong khoang [a,b]")
        print("0. Thoat")

        chon = int(input("Chon chuc nang: "))

        if chon == 1:
            a = int(input("Nhap a: "))
            b = int(input("Nhap b: "))
            print("Ket qua:", tong_2_so(a, b))

        elif chon == 2:
            ds = list(map(int, input("Nhap cac so cach nhau boi dau cach: ").split()))
            print("Ket qua:", tong_nhieu_so(*ds))

        elif chon == 3:
            n = int(input("Nhap n: "))
            print("La so nguyen to?" , la_so_nguyen_to(n))

        elif chon == 4:
            a = int(input("Nhap a: "))
            b = int(input("Nhap b: "))
            print("Cac so nguyen to:", tim_so_nguyen_to(a, b))

        elif chon == 5:
            n = int(input("Nhap n: "))
            print("La so hon hao?" , la_so_hoan_hao(n))

        elif chon == 6:
            a = int(input("Nhap a: "))
            b = int(input("Nhap b: "))
            print("Cac so hoan hao:", tim_so_hoan_hao(a, b))

        elif chon == 0:
            print("Thoat chuong trinh!")
            break

        else:
            print("Chon sai, nhap lai!")

menu()