import sys
import re
import os
from datetime import date
from PyQt6 import uic
from PyQt6.QtWidgets import *

def check_password(pw):
    return (len(pw) >= 8 and
            re.search(r"[a-z]", pw) and
            re.search(r"[A-Z]", pw) and
            re.search(r"[0-9]", pw) and
            re.search(r"[^a-zA-Z0-9]", pw))

def is_valid_date(day, month, year):
    """Kiểm tra ngày tháng năm có hợp lệ không"""
    try:
        date(year, month, day)
        return True
    except ValueError:
        return False

class MyApp(QDialog):
    def __init__(self):
        super().__init__()

        # Load file UI
        ui_file = os.path.join(os.path.dirname(__file__), "dangkithanhvien.ui")
        if not os.path.exists(ui_file):
            QMessageBox.critical(self, "Lỗi", f"Không tìm thấy file: {ui_file}")
            return
        uic.loadUi(ui_file, self)

        # Kết nối nút
        self.pushButton.clicked.connect(self.dangky)
        
        # Kết nối checkbox để chỉ chọn một giới tính
        self.checkBox.stateChanged.connect(self.on_gender_changed)
        self.checkBox_2.stateChanged.connect(self.on_gender_changed)
    
    def on_gender_changed(self):
        """Đảm bảo chỉ chọn một giới tính"""
        if self.checkBox.isChecked() and self.checkBox_2.isChecked():
            if self.sender() == self.checkBox:
                self.checkBox_2.setChecked(False)
            else:
                self.checkBox.setChecked(False)

    def dangky(self):
        # Lấy dữ liệu
        ho = self.textEdit.toPlainText().strip()
        ten = self.textEdit_2.toPlainText().strip()
        contact = self.textEdit_3.toPlainText().strip()
        password = self.textEdit_4.toPlainText().strip()
        
        # Lấy ngày sinh (Ngày - Tháng - Năm)
        day = self.spinBox.value()
        month = self.spinBox_2.value()
        year = self.spinBox_3.value()

        # Check rỗng
        if not ho or not ten or not contact or not password:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ thông tin")
            return

        # Check ngày sinh hợp lệ
        if not is_valid_date(day, month, year):
            QMessageBox.warning(self, "Lỗi", "Ngày sinh không hợp lệ!")
            return
        
        # Check giới tính
        if not self.checkBox.isChecked() and not self.checkBox_2.isChecked():
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn giới tính")
            return

        # Check mật khẩu
        if not check_password(password):
            QMessageBox.warning(
                self,
                "Lỗi",
                "Mật khẩu ≥ 8 ký tự, có chữ hoa, chữ thường, số và ký tự đặc biệt"
            )
            return

        # Check checkbox (bạn có 3 checkbox, mình dùng cái thứ 3)
        if not self.checkBox_3.isChecked():
            QMessageBox.warning(self, "Lỗi", "Bạn phải đồng ý điều khoản")
            return

        # Thành công
        gioi_tinh = "Nam" if self.checkBox.isChecked() else "Nữ"
        ngay_sinh = f"{day:02d}/{month:02d}/{year}"
        QMessageBox.information(
            self,
            "Thành công",
            f"Đăng ký thành công!\n\nHọ tên: {ho} {ten}\nNgày sinh: {ngay_sinh}\nGiới tính: {gioi_tinh}"
        )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec())