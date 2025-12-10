import _thread
import sys

from PyQt6.QtCore import pyqtSlot
from PyQt6.QtWidgets import *

from CorePaper import CorePaper
from PurpurCore import PurpurCore


class DownloadWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MC Installer")
        self.resize(1000, 500)
        with open("./styles/style.css", "r") as f:
            style = f.read()
            self.setStyleSheet(style)

        self.paper_core = CorePaper()
        self.purpur_core = PurpurCore()

        self.versions = []

        self.servers = {"Paper": self.paper_core, "Purpur": self.purpur_core}
        for v in self.servers:
            core = self.servers.get(v)
            core.update()

        self.version_combo_box = QComboBox(self)
        self.version_combo_box.addItems(self.versions)
        self.version_combo_box.setEditable(True)

        self.server_combo_box = QComboBox(self)
        self.server_combo_box.addItems(self.servers.keys())
        self.server_combo_box.currentTextChanged.connect(self.get_versions)

        self.path_line_edit = QLineEdit()

        self.browse_button = QPushButton()
        self.browse_button.setText("Browse Directories")
        self.browse_button.clicked.connect(self.file_dialog)

        self.download_button = QPushButton()
        self.download_button.setText("Download")
        self.download_button.clicked.connect(self.download_thread)

        hbl = QHBoxLayout()
        hbl.addWidget(self.server_combo_box)
        hbl.addWidget(self.version_combo_box)

        hbl_2 = QHBoxLayout()
        hbl_2.addStretch()
        hbl_2.addWidget(self.download_button)

        hbl_3 = QHBoxLayout()
        hbl_3.addWidget(self.path_line_edit)
        hbl_3.addWidget(self.browse_button)

        vbl = QVBoxLayout()
        vbl.addLayout(hbl)
        vbl.addLayout(hbl_3)
        vbl.addStretch()
        vbl.addLayout(hbl_2)

        hbl_main = QHBoxLayout()

        vbl_servers = QVBoxLayout()

        button_group = QButtonGroup(self)
        button_group.setExclusive(True)
        for server in self.servers.keys():
            button = QPushButton()
            button.setStyleSheet("""
            QPushButton { border: none; border-radius: 5px; padding: 5px 10px }
            QPushButton:hover { background-color: #105d14; }
            QPushButton:pressed, QPushButton:checked { background-color: #188b1e }
            """)
            button.setText(server)
            button.setCheckable(True)
            button.clicked.connect(self.get_versions)
            button_group.addButton(button)
            vbl_servers.addWidget(button)


        vbl_servers.addStretch()

        hbl_main.addLayout(vbl_servers, 1)
        hbl_main.addLayout(vbl, 6)

        self.setLayout(hbl_main)

    def get_versions(self):
        sender = self.sender()
        if isinstance(sender, QPushButton):
            s = sender.text()
        else:
            return
        core = self.servers.get(s)
        self.versions.clear()
        self.versions = core.versions
        self.version_combo_box.addItems(self.versions)
        print(self.versions)

    def download(self):
        core_text = self.server_combo_box.currentText()
        version = self.version_combo_box.currentText()
        core = self.servers.get(core_text)
        core.chosen_version = version
        core.download("./output/")

    def download_thread(self):
        _thread.start_new_thread(self.download, ())

    @pyqtSlot()
    def file_dialog(self):
        fname = QFileDialog.getOpenFileName(
            self,
            "Open File",
            "${HOME}",
            "All Files (*);; Python Files (*.py);; PNG Files (*.png)",
        )
        self.path_line_edit.setText(fname[0])


app = QApplication(sys.argv)

window = DownloadWindow()
window.show()

app.exec()
