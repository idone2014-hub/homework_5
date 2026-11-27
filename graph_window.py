import csv
import os

import matplotlib.pyplot as plt
from PySide6.QtCore import Qt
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
        self.plot_filename = "heat_transfer_plot.png"

        self.fig, self.ax = plt.subplots(figsize=(6.0, 4.2), dpi=300)
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")
        self.resize(860, 480)

        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(24, 20, 24, 20)
        main_layout.setSpacing(20)

        self.plot_label = QLabel()
        self.plot_label.setFixedSize(600, 420)
        self.plot_label.setScaledContents(True)
        self.plot_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.plot_label.setStyleSheet(
            "background-color: #fffdf9; border: 2px solid #d6c5b3; "
            "border-radius: 12px; padding: 6px;"
        )
        main_layout.addWidget(self.plot_label)

        controls_layout = QVBoxLayout()
        controls_layout.setSpacing(12)

        select_body_label = QLabel("Select Body:")
        controls_layout.addWidget(select_body_label)

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])
        controls_layout.addWidget(self.body_combo)

        self.draw_button = QPushButton("Draw")
        self.draw_button.clicked.connect(self.draw_clicked)
        controls_layout.addWidget(self.draw_button)

        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_clicked)
        controls_layout.addWidget(self.clear_button)

        self.export_button = QPushButton("Export to CSV")
        self.export_button.clicked.connect(self.export_clicked)
        controls_layout.addWidget(self.export_button)

        controls_layout.addStretch()

        self.close_button = QPushButton("Close")
        self.close_button.clicked.connect(self.close_clicked)
        controls_layout.addWidget(self.close_button)

        main_layout.addLayout(controls_layout)
        self.setLayout(main_layout)

        self.reset_plot_axes()

    def style_axes(self):
        self.fig.patch.set_facecolor("#fffdf9")
        self.ax.set_facecolor("#fffdf9")

        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)
        self.ax.spines["left"].set_color("#6f4e37")
        self.ax.spines["left"].set_linewidth(1.2)
        self.ax.spines["bottom"].set_color("#6f4e37")
        self.ax.spines["bottom"].set_linewidth(1.2)

        self.ax.set_title(
            "Temperature vs. Time",
            color="#2b1d14",
            fontsize=13,
            fontweight="bold",
            pad=12,
        )
        self.ax.set_xlabel("Time (s)", color="#4a3525", fontsize=11, labelpad=8)
        self.ax.set_ylabel("Temperature (°C)", color="#4a3525", fontsize=11, labelpad=8)
        self.ax.tick_params(colors="#4a3525", labelsize=10)
        self.ax.grid(True, linestyle="--", alpha=0.45, color="#cbbba8")

    def reset_plot_axes(self):
        self.ax.clear()
        self.style_axes()
        self.ax.set_xlim(0, 10)
        self.ax.set_ylim(0, 200)
        self.update_plot_image()

    def update_plot_image(self):
        self.fig.tight_layout()
        self.fig.savefig(self.plot_filename, dpi=300)
        pixmap = QPixmap(self.plot_filename)
        self.plot_label.setPixmap(pixmap)

    def draw_clicked(self):
        if self.main_window is None:
            return

        times = self.main_window.time_history
        if len(times) == 0:
            return

        selected_body = self.body_combo.currentText()
        if selected_body == "Body 1":
            temperatures = self.main_window.body1_temp_history
            self.ax.plot(
                times,
                temperatures,
                label="Body 1",
                color="#c25934",
                linewidth=2.4,
            )
        else:
            temperatures = self.main_window.body2_temp_history
            self.ax.plot(
                times,
                temperatures,
                label="Body 2",
                color="#2b1d14",
                linewidth=2.4,
            )

        self.ax.relim()
        self.ax.autoscale_view()
        self.ax.legend(
            facecolor="#faf5ee",
            edgecolor="#d6c5b3",
            fontsize=10,
            frameon=True,
        )
        self.update_plot_image()

    def clear_clicked(self):
        self.reset_plot_axes()

    def export_clicked(self):
        if self.main_window is None:
            return

        times = self.main_window.time_history
        temp1_list = self.main_window.body1_temp_history
        temp2_list = self.main_window.body2_temp_history

        if len(times) == 0:
            return

        csv_filename = "heat_transfer_results.csv"
        with open(csv_filename, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(
                ["Time (s)", "Body 1 Temperature (°C)", "Body 2 Temperature (°C)"]
            )
            for i in range(len(times)):
                writer.writerow(
                    [
                        round(times[i], 3),
                        round(temp1_list[i], 3),
                        round(temp2_list[i], 3),
                    ]
                )

        os.startfile(csv_filename)

    def close_clicked(self):
        self.hide()