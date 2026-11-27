import matplotlib.pyplot as plt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class GraphWindow(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")
        self.setStyleSheet(
            "QWidget { background-color: #f3f6fa; color: #1f2937; }"
            "QLabel { color: #1f2937; }"
            "QPushButton { background-color: #2457a7; color: white; "
            "border: 1px solid #194783; border-radius: 5px; padding: 8px; }"
        )

        layout = QHBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(18)

        figure, axes = plt.subplots(1, 1)
        axes.set_xlabel("Time (s)")
        axes.set_ylabel("Temperature (°C)")
        axes.set_xlim(0, 10)
        axes.set_ylim(0, 200)
        figure.tight_layout()
        figure.savefig("empty_plot.png")
        plt.close(figure)

        plot_label = QLabel()
        plot_label.setPixmap(QPixmap("empty_plot.png"))
        plot_label.setScaledContents(True)
        plot_label.setMinimumSize(540, 380)
        plot_label.setStyleSheet(
            "background-color: white; border: 1px solid #cbd5e1; "
            "border-radius: 5px;"
        )
        layout.addWidget(plot_label, 1)

        controls_layout = QVBoxLayout()
        controls_layout.setSpacing(12)

        body_selector = QComboBox()
        body_selector.addItems(["Body 1", "Body 2"])
        controls_layout.addWidget(body_selector)

        draw_button = QPushButton("Draw")
        draw_button.clicked.connect(self.draw_clicked)
        controls_layout.addWidget(draw_button)

        clear_button = QPushButton("Clear")
        clear_button.clicked.connect(self.clear_clicked)
        controls_layout.addWidget(clear_button)

        export_button = QPushButton("Export to CSV")
        export_button.clicked.connect(self.export_clicked)
        controls_layout.addWidget(export_button)

        controls_layout.addStretch()
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.hide)
        controls_layout.addWidget(close_button)
        layout.addLayout(controls_layout)

        self.setLayout(layout)

    def draw_clicked(self):
        pass

    def clear_clicked(self):
        pass

    def export_clicked(self):
        pass

