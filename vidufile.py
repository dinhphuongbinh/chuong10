#bai1
n = int(input("Nhập số dòng cần đọc: "))
with open("input.txt", "r", encoding="utf-8") as f:
    for i in range(n):
        line = f.readline()
        if not line:
            break
        print(line.strip())
#bai2
text = input("Nhập đoạn văn bản: ")

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(text)

# Đọc lại và hiển thị
with open("output.txt", "r", encoding="utf-8") as f:
    print("Nội dung trong file:")
    print(f.read())
#bai3
with open("demo_file1.txt", "w", encoding="utf-8") as f:
    f.write("Thuc\nhanh\nvoi\nfile\nIO\n")
    with open("demo_file1.txt", "r", encoding="utf-8") as f:
    content = f.read().replace("\n", " ")
    print(content)
    with open("demo_file1.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

