import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from about_window import AboutWindow
from graph_window import GraphWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Conduction Simulator")
        self.setMinimumSize(900, 560)
        self.setStyleSheet(
            "QWidget { background-color: #eef3f8; color: #1f2937; }"
            "QLabel { color: #1f2937; }"
            "QPushButton { background-color: #2457a7; color: white; "
            "border: 1px solid #194783; border-radius: 5px; padding: 8px 14px; }"
            "QPushButton:checked { background-color: #17365f; }"
            "QComboBox, QDoubleSpinBox { background-color: white; color: #1f2937; "
            "border: 1px solid #aebdce; border-radius: 4px; padding: 5px; }"
        )

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(24, 20, 24, 20)
        main_layout.setSpacing(18)

        header_layout = QHBoxLayout()
        title = QLabel("Heat Conduction")
        title.setStyleSheet("font-size: 26px; font-weight: bold; color: #17365f;")
        header_layout.addWidget(title)
        header_layout.addStretch()

        graph_button = QPushButton("Open Graph")
        graph_button.clicked.connect(self.open_graph_window)
        header_layout.addWidget(graph_button)

        about_button = QPushButton("About")
        about_button.clicked.connect(self.open_about_window)
        header_layout.addWidget(about_button)
        main_layout.addLayout(header_layout)

        intro = QLabel(
            "Set up two bodies to explore heat conduction. "
            "Simulation controls will be added in a later stage."
        )
        intro.setWordWrap(True)
        intro.setStyleSheet("font-size: 14px;")
        main_layout.addWidget(intro)

        bodies_layout = QHBoxLayout()
        bodies_layout.setSpacing(18)
        bodies_layout.addWidget(self.create_body_panel("Body 1"))
        bodies_layout.addWidget(self.create_body_panel("Body 2"))
        main_layout.addLayout(bodies_layout, 1)

        self.setLayout(main_layout)

    def create_body_panel(self, body_name):
        panel = QWidget()
        panel.setStyleSheet(
            "QWidget { background-color: white; border: 1px solid #cbd5e1; "
            "border-radius: 6px; }"
            "QLabel { background-color: transparent; border: none; }"
            "QComboBox, QDoubleSpinBox { background-color: white; color: #1f2937; "
            "border: 1px solid #aebdce; border-radius: 4px; padding: 5px; }"
        )

        panel_layout = QVBoxLayout()
        panel_layout.setContentsMargins(18, 16, 18, 16)
        panel_layout.setSpacing(12)

        title = QLabel(body_name)
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #17365f;")
        panel_layout.addWidget(title)

        content_layout = QHBoxLayout()
        temperature_slider = QSlider(Qt.Orientation.Vertical)
        temperature_slider.setRange(0, 200)
        temperature_slider.setValue(100)
        content_layout.addWidget(temperature_slider)

        form_layout = QFormLayout()
        material_selector = QComboBox()
        material_selector.addItems(["Copper", "Aluminum", "Iron"])
        form_layout.addRow("Material", material_selector)

        mass_input = QDoubleSpinBox()
        mass_input.setRange(0.1, 1000.0)
        mass_input.setValue(100.0)
        mass_input.setSuffix(" g")
        form_layout.addRow("Mass", mass_input)

        specific_heat_input = QDoubleSpinBox()
        specific_heat_input.setRange(0.01, 1000.0)
        specific_heat_input.setValue(0.39)
        specific_heat_input.setSuffix(" J/g°C")
        form_layout.addRow("Specific heat", specific_heat_input)

        temperature_input = QDoubleSpinBox()
        temperature_input.setRange(0.0, 200.0)
        temperature_input.setValue(100.0)
        temperature_input.setSuffix(" °C")
        form_layout.addRow("Temperature", temperature_input)

        content_layout.addLayout(form_layout, 1)
        panel_layout.addLayout(content_layout, 1)
        panel.setLayout(panel_layout)
        return panel

    def open_about_window(self):
        self.about_window.show()

    def open_graph_window(self):
        self.graph_window.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())