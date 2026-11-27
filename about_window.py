from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget


class AboutWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("About - Heat Conduction")
        self.setStyleSheet(
            "QWidget { background-color: #f3f6fa; color: #1f2937; }"
            "QLabel { color: #1f2937; }"
            "QPushButton { background-color: #2457a7; color: white; "
            "border: 1px solid #194783; border-radius: 5px; padding: 8px 18px; }"
        )

        layout = QVBoxLayout()
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(14)

        title = QLabel("Heat Conduction Simulator")
        title.setStyleSheet("font-size: 23px; font-weight: bold; color: #17365f;")
        layout.addWidget(title)

        description = QLabel(
            "Explore how heat moves between bodies at different temperatures. "
            "This simulator was written by Ido Nesher."
        )
        description.setWordWrap(True)
        description.setStyleSheet("font-size: 14px;")
        layout.addWidget(description)

        image_label = QLabel()
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        image_label.setMinimumSize(420, 220)
        image_label.setStyleSheet(
            "background-color: white; color: #64748b; "
            "border: 1px solid #cbd5e1; border-radius: 6px; padding: 8px;"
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
            '<a href="https://github.com/idone2014-hub">GitHub Repository</a>'
        )
        repository_link.setOpenExternalLinks(True)
        repository_link.setStyleSheet("font-size: 14px; color: #1456a0;")
        layout.addWidget(repository_link)

        close_layout = QHBoxLayout()
        close_layout.addStretch()
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.hide)
        close_layout.addWidget(close_button)
        layout.addLayout(close_layout)

        self.setLayout(layout)

