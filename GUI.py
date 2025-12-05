import sys

from PyQt6.QtWidgets import *

from CorePaper import CorePaper


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.paper_core = CorePaper()

        self.setWindowTitle("MC Installer")
        self.resize(250, 100)
        version_combo_box = QComboBox(self)
        hbl = QHBoxLayout()
        hbl.addWidget(version_combo_box)
        self.paper_core.update()
        versions = self.paper_core.versions
        versions.append("coming soon")
        version_combo_box.addItems(versions)




app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()
