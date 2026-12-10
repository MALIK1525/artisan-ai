import os
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtWidgets import QApplication
from application.main import MainWindow

def test_window_builds():
    app = QApplication.instance() or QApplication([])
    w = MainWindow()
    assert w.windowTitle() == "ARTISAN AI"
