import ctypes
import sys
import os

# ================================================================
# BƯỚC 1: Xử lý subprocess của QtWebEngine TRƯỚC TIÊN
# Khi đóng gói bằng PyInstaller, QtWebEngine chạy lại chính .exe
# với các tham số như --type=renderer, --type=gpu-process, v.v.
# Phải thoát ngay lập tức — KHÔNG khởi tạo bất cứ thứ gì.
# ================================================================
if getattr(sys, 'frozen', False):
    import multiprocessing
    multiprocessing.freeze_support()

    # Đây là subprocess nội bộ của QtWebEngine → thoát ngay, không mở UI
    if any(arg.startswith('--type=') for arg in sys.argv):
        sys.exit(0)

# ================================================================
# BƯỚC 2: Single-instance guard
# Chỉ cho phép 1 cửa sổ app chạy tại một thời điểm
# ================================================================
_kernel32 = ctypes.windll.kernel32
_MUTEX = _kernel32.CreateMutexW(None, False, "Reader3T_PDF_SingleInstance_v101")
if _kernel32.GetLastError() == 183:   # ERROR_ALREADY_EXISTS
    sys.exit(0)

# ================================================================
# BƯỚC 3: Khởi tạo app bình thường
# ================================================================
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QFont
from PyQt6.QtCore import QLocale, QLibraryInfo, QTranslator, Qt
import qdarktheme

from app.window import PDFReaderApp
from styles.theme import STYLESHEET

if __name__ == "__main__":
    QApplication.setAttribute(Qt.ApplicationAttribute.AA_ShareOpenGLContexts)

    app = QApplication(sys.argv)

    qt_translator = QTranslator()
    qtbase_path = QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)
    qt_translator.load(QLocale("vi_VN"), "qtbase", "_", qtbase_path)
    app.installTranslator(qt_translator)

    app.setStyleSheet(qdarktheme.load_stylesheet("dark"))
    app.setStyleSheet(app.styleSheet() + STYLESHEET)
    app.setFont(QFont("Segoe UI", 10))

    window = PDFReaderApp()
    window.show()
    sys.exit(app.exec())