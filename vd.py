class HocVien:
    # a) Tạo class học viên với các thuộc tính tương ứng
    def __init__(self, ho_ten, ngay_sinh, email, dien_thoai, dia_chi, lop):
        self.ho_ten = ho_ten
        self.ngay_sinh = ngay_sinh
        self.email = email
        self.dien_thoai = dien_thoai
        self.dia_chi = dia_chi
        self.lop = lop

    # b) Tạo phương thức show_info trả về đầy đủ thông tin
    def show_info(self):
        return (f"Ho ten: {self.ho_ten}\n"
                f"Ngay sinh: {self.ngay_sinh}\n"
                f"Email: {self.email}\n"
                f"Đien thoai: {self.dien_thoai}\n"
                f"Đia chi: {self.dia_chi}\n"
                f"Lop: {self.lop}\n")

    # c) Tạo phương thức change_info với tham số mặc định
    def change_info(self, dia_chi="Ha Noi", lop="IT12.x"):
        self.dia_chi = dia_chi
        self.lop = lop
        print("da cap nhat thong tin thanh cong")

# d) Chương trình chính (Main)
if __name__ == "__main__":
    # Tạo đối tượng thuộc lớp học viên
    hv1 = HocVien("Nguyễn Văn A", "01/01/2000", "vana@gmail.com", "0987654321", "Đà Nẵng", "IT10.A")

    # Gọi phương thức show_info để xem thông tin ban đầu
    print("Thong tin ban đau:")
    print(hv1.show_info())

    # Gọi phương thức change_info sử dụng các tham số mặc định
    hv1.change_info()

    # Gọi lại show_info để kiểm tra kết quả thay đổi
    print("Thong tin sau khi thay doi:")
    print(hv1.show_info())