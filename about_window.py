from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget


class AboutWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("About - Heat Conduction")

        layout = QVBoxLayout()
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(14)

        title = QLabel("Heat Conduction Simulation")
        title.setStyleSheet("font-size: 23px; font-weight: bold;")
        layout.addWidget(title)

        description = QLabel(
            "A visual introduction to heat transfer between two bodies with "
            "different temperatures."
        )
        description.setWordWrap(True)
        description.setStyleSheet("font-size: 14px;")
        layout.addWidget(description)

        image_label = QLabel()
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        image_label.setMinimumSize(420, 220)
        image_label.setStyleSheet(
            "background-color: #fffdf9; color: #4a3525; "
            "border: 1px solid #d6c5b3; border-radius: 6px; padding: 8px;"
        )
        pixmap = QPixmap("about_image.png")
        if not pixmap.isNull():
            image_label.setPixmap(
                pixmap.scaled(
                    500,
                    260,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        else:
            image_label.setText("About image will appear here")
        layout.addWidget(image_label)

        repository_link = QLabel(
            '<a href="https://github.com/idone2014-hub/homework_5" '
            'style="color: #9a3412; font-weight: bold; text-decoration: underline;">'
            "https://github.com/idone2014-hub/homework_5</a>"
        )
        repository_link.setOpenExternalLinks(True)
        repository_link.setStyleSheet("font-size: 14px; color: #9a3412;")
        layout.addWidget(repository_link)

        close_layout = QHBoxLayout()
        close_layout.addStretch()
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.hide)
        close_layout.addWidget(close_button)
        layout.addLayout(close_layout)

        self.setLayout(layout)

