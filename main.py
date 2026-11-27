import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QGridLayout,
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
        self.setWindowTitle("Heat Transfer")
        self.resize(900, 560)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(32, 24, 32, 20)
        main_layout.setSpacing(22)

        top_row = QHBoxLayout()
        top_row.setSpacing(24)

        body_1_layout = QHBoxLayout()
        body_1_layout.setSpacing(12)
        self.body_1_slider = QSlider(Qt.Orientation.Vertical)
        self.body_1_slider.setRange(0, 200)
        self.body_1_slider.setValue(200)
        self.body_1_slider.setFixedHeight(200)
        body_1_layout.addWidget(self.body_1_slider)

        self.body_1_visual = QLabel()
        self.body_1_visual.setFixedSize(145, 200)
        self.body_1_visual.setStyleSheet(
            "background-color: rgb(255, 0, 0); border-radius: 14px; "
            "border: 2px solid #cbd5e1;"
        )
        body_1_layout.addWidget(self.body_1_visual)
        top_row.addLayout(body_1_layout, 1)

        center_widget = QWidget()
        center_widget.setFixedHeight(200)
        center_layout = QVBoxLayout()
        center_layout.setSpacing(8)
        center_layout.addStretch()
        conductivity_label = QLabel("Conductivity")
        conductivity_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        center_layout.addWidget(conductivity_label)

        self.conductivity_input = QDoubleSpinBox()
        self.conductivity_input.setRange(0.01, 100.0)
        self.conductivity_input.setValue(1.00)
        self.conductivity_input.setDecimals(2)
        self.conductivity_input.setSuffix(" J/s°C")
        center_layout.addWidget(self.conductivity_input)

        bridge_label = QLabel("→")
        bridge_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        bridge_label.setFixedHeight(26)
        bridge_label.setStyleSheet(
            "background-color: #cbd5e1; border-top: 2px solid #94a3b8; "
            "border-bottom: 2px solid #94a3b8; color: #0f172a; font-size: 18px;"
        )
        center_layout.addWidget(bridge_label)

        bridge_caption = QLabel("Conductivity Bridge")
        bridge_caption.setAlignment(Qt.AlignmentFlag.AlignCenter)
        center_layout.addWidget(bridge_caption)
        center_layout.addStretch()
        center_widget.setLayout(center_layout)
        top_row.addWidget(center_widget, 2, Qt.AlignmentFlag.AlignVCenter)

        body_2_layout = QHBoxLayout()
        body_2_layout.setSpacing(12)
        self.body_2_visual = QLabel()
        self.body_2_visual.setFixedSize(145, 200)
        self.body_2_visual.setStyleSheet(
            "background-color: rgb(0, 0, 0); border-radius: 14px; "
            "border: 2px solid #cbd5e1;"
        )
        body_2_layout.addWidget(self.body_2_visual)

        self.body_2_slider = QSlider(Qt.Orientation.Vertical)
        self.body_2_slider.setRange(0, 200)
        self.body_2_slider.setValue(0)
        self.body_2_slider.setFixedHeight(200)
        body_2_layout.addWidget(self.body_2_slider)
        top_row.addLayout(body_2_layout, 1)
        main_layout.addLayout(top_row, 1)

        controls_row = QHBoxLayout()
        controls_row.setSpacing(28)

        body_1_parameters = QGridLayout()
        body_1_parameters.setSpacing(10)

        body_1_temperature_label = QLabel("Temp.")
        self.body_1_temperature = QDoubleSpinBox()
        self.body_1_temperature.setRange(0.0, 200.0)
        self.body_1_temperature.setValue(200.0)
        self.body_1_temperature.setDecimals(1)
        self.body_1_temperature.setSuffix(" °C")
        self.body_1_temperature.setReadOnly(True)
        body_1_parameters.addWidget(body_1_temperature_label, 0, 0)
        body_1_parameters.addWidget(self.body_1_temperature, 0, 1)

        body_1_mass_label = QLabel("Mass")
        self.body_1_mass = QDoubleSpinBox()
        self.body_1_mass.setRange(0.1, 1000.0)
        self.body_1_mass.setValue(10.00)
        self.body_1_mass.setDecimals(2)
        self.body_1_mass.setSuffix(" kg")
        body_1_parameters.addWidget(body_1_mass_label, 1, 0)
        body_1_parameters.addWidget(self.body_1_mass, 1, 1)

        body_1_heat_capacity_label = QLabel("H. Cap.")
        self.body_1_heat_capacity = QDoubleSpinBox()
        self.body_1_heat_capacity.setRange(0.01, 100.0)
        self.body_1_heat_capacity.setValue(0.40)
        self.body_1_heat_capacity.setDecimals(2)
        self.body_1_heat_capacity.setSuffix(" J/kg°C")
        body_1_parameters.addWidget(body_1_heat_capacity_label, 2, 0)
        body_1_parameters.addWidget(self.body_1_heat_capacity, 2, 1)
        controls_row.addLayout(body_1_parameters, 1)

        action_buttons = QVBoxLayout()
        action_buttons.setSpacing(9)

        self.start_button = QPushButton("Start")
        self.start_button.setObjectName("startButton")
        self.start_button.setCheckable(True)
        action_buttons.addWidget(self.start_button)

        self.graphs_button = QPushButton("Graphs")
        self.graphs_button.setObjectName("graphsButton")
        self.graphs_button.clicked.connect(self.open_graph_window)
        action_buttons.addWidget(self.graphs_button)

        self.about_button = QPushButton("About")
        self.about_button.setObjectName("aboutButton")
        self.about_button.clicked.connect(self.open_about_window)
        action_buttons.addWidget(self.about_button)
        controls_row.addLayout(action_buttons, 1)

        body_2_parameters = QGridLayout()
        body_2_parameters.setSpacing(10)

        self.body_2_temperature = QDoubleSpinBox()
        self.body_2_temperature.setRange(0.0, 200.0)
        self.body_2_temperature.setValue(0.0)
        self.body_2_temperature.setDecimals(1)
        self.body_2_temperature.setSuffix(" °C")
        self.body_2_temperature.setReadOnly(True)
        body_2_temperature_label = QLabel("Temp.")
        body_2_parameters.addWidget(self.body_2_temperature, 0, 0)
        body_2_parameters.addWidget(body_2_temperature_label, 0, 1)

        self.body_2_mass = QDoubleSpinBox()
        self.body_2_mass.setRange(0.1, 1000.0)
        self.body_2_mass.setValue(10.00)
        self.body_2_mass.setDecimals(2)
        self.body_2_mass.setSuffix(" kg")
        body_2_mass_label = QLabel("Mass")
        body_2_parameters.addWidget(self.body_2_mass, 1, 0)
        body_2_parameters.addWidget(body_2_mass_label, 1, 1)

        self.body_2_heat_capacity = QDoubleSpinBox()
        self.body_2_heat_capacity.setRange(0.01, 100.0)
        self.body_2_heat_capacity.setValue(0.40)
        self.body_2_heat_capacity.setDecimals(2)
        self.body_2_heat_capacity.setSuffix(" J/kg°C")
        body_2_heat_capacity_label = QLabel("H. Cap.")
        body_2_parameters.addWidget(self.body_2_heat_capacity, 2, 0)
        body_2_parameters.addWidget(body_2_heat_capacity_label, 2, 1)
        controls_row.addLayout(body_2_parameters, 1)
        main_layout.addLayout(controls_row)

        footer_layout = QHBoxLayout()
        github_link = QLabel(
            'GitHub Project: <a href="https://github.com/idone2014-hub/homework_5">'
            "https://github.com/idone2014-hub/homework_5</a>"
        )
        github_link.setOpenExternalLinks(True)
        github_link.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer_layout.addWidget(github_link)
        main_layout.addLayout(footer_layout)

        self.setLayout(main_layout)

    def open_about_window(self):
        self.about_window.show()

    def open_graph_window(self):
        self.graph_window.show()

    def closeEvent(self, event):
        self.about_window.close()
        self.graph_window.close()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    with open("style.qss", "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())
