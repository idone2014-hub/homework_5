import sys

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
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
from Body import Body
from graph_window import GraphWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)

        self.body1 = None
        self.body2 = None
        self.dt = 0.05
        self.current_time = 0.0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.resize(920, 620)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(32, 24, 32, 20)
        main_layout.setSpacing(20)

        top_row = QHBoxLayout()
        top_row.setSpacing(0)

        body_1_layout = QHBoxLayout()
        body_1_layout.setSpacing(12)
        body_1_layout.setContentsMargins(0, 0, 0, 0)
        self.body_1_slider = QSlider(Qt.Orientation.Vertical)
        self.body_1_slider.setRange(0, 200)
        self.body_1_slider.setValue(200)
        self.body_1_slider.setFixedHeight(200)
        self.body_1_slider.valueChanged.connect(self.left_temperature_changed)
        body_1_layout.addWidget(self.body_1_slider)

        self.body_1_visual = QLabel()
        self.body_1_visual.setFixedSize(145, 200)
        self.body_1_visual.setStyleSheet(
            "background-color: rgb(255, 0, 0); border-radius: 14px; "
            "border: 2px solid #d6c5b3;"
        )
        body_1_layout.addWidget(self.body_1_visual)
        top_row.addLayout(body_1_layout)

        center_widget = QWidget()
        center_widget.setFixedHeight(210)
        center_layout = QVBoxLayout()
        center_layout.setContentsMargins(0, 0, 0, 0)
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
        self.conductivity_input.valueChanged.connect(self.update_bridge_display)
        center_layout.addWidget(
            self.conductivity_input, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        self.bridge_label = QLabel("→")
        self.bridge_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.bridge_label.setFixedHeight(28)
        self.bridge_label.setStyleSheet(
            "background-color: #cbbba8; border-top: 2px solid #a89682; "
            "border-bottom: 2px solid #a89682; color: #2b1d14; "
            "font-size: 18px; font-weight: bold;"
        )
        center_layout.addWidget(self.bridge_label)

        self.heat_flow_label = QLabel("Heat Flow: 200.0 W")
        self.heat_flow_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        center_layout.addWidget(self.heat_flow_label)

        center_layout.addStretch()
        center_widget.setLayout(center_layout)
        top_row.addWidget(center_widget, 1, Qt.AlignmentFlag.AlignVCenter)

        body_2_layout = QHBoxLayout()
        body_2_layout.setSpacing(12)
        body_2_layout.setContentsMargins(0, 0, 0, 0)
        self.body_2_visual = QLabel()
        self.body_2_visual.setFixedSize(145, 200)
        self.body_2_visual.setStyleSheet(
            "background-color: rgb(0, 0, 0); border-radius: 14px; "
            "border: 2px solid #d6c5b3;"
        )
        body_2_layout.addWidget(self.body_2_visual)

        self.body_2_slider = QSlider(Qt.Orientation.Vertical)
        self.body_2_slider.setRange(0, 200)
        self.body_2_slider.setValue(0)
        self.body_2_slider.setFixedHeight(200)
        self.body_2_slider.valueChanged.connect(self.right_temperature_changed)
        body_2_layout.addWidget(self.body_2_slider)
        top_row.addLayout(body_2_layout)
        main_layout.addLayout(top_row, 1)

        controls_row = QHBoxLayout()
        controls_row.setSpacing(28)

        body_1_parameters = QGridLayout()
        body_1_parameters.setSpacing(10)

        body_1_material_label = QLabel("Material")
        self.body_1_material = QComboBox()
        self.body_1_material.addItems(
            ["Custom", "Copper", "Iron", "Glass", "Aluminum", "Water"]
        )
        self.body_1_material.currentTextChanged.connect(self.left_material_changed)
        body_1_parameters.addWidget(body_1_material_label, 0, 0)
        body_1_parameters.addWidget(self.body_1_material, 0, 1)

        body_1_temperature_label = QLabel("Temp.")
        self.body_1_temperature = QDoubleSpinBox()
        self.body_1_temperature.setRange(0.0, 200.0)
        self.body_1_temperature.setValue(200.0)
        self.body_1_temperature.setDecimals(1)
        self.body_1_temperature.setSuffix(" °C")
        self.body_1_temperature.setReadOnly(True)
        body_1_parameters.addWidget(body_1_temperature_label, 1, 0)
        body_1_parameters.addWidget(self.body_1_temperature, 1, 1)

        body_1_mass_label = QLabel("Mass")
        self.body_1_mass = QDoubleSpinBox()
        self.body_1_mass.setRange(0.1, 1000.0)
        self.body_1_mass.setValue(10.00)
        self.body_1_mass.setDecimals(2)
        self.body_1_mass.setSuffix(" kg")
        body_1_parameters.addWidget(body_1_mass_label, 2, 0)
        body_1_parameters.addWidget(self.body_1_mass, 2, 1)

        body_1_heat_capacity_label = QLabel("H. Cap.")
        self.body_1_heat_capacity = QDoubleSpinBox()
        self.body_1_heat_capacity.setRange(0.01, 100.0)
        self.body_1_heat_capacity.setValue(0.40)
        self.body_1_heat_capacity.setDecimals(2)
        self.body_1_heat_capacity.setSuffix(" J/kg°C")
        self.body_1_heat_capacity.valueChanged.connect(
            self.left_heat_capacity_changed
        )
        body_1_parameters.addWidget(body_1_heat_capacity_label, 3, 0)
        body_1_parameters.addWidget(self.body_1_heat_capacity, 3, 1)
        controls_row.addLayout(body_1_parameters, 1)

        action_buttons = QVBoxLayout()
        action_buttons.setSpacing(9)

        self.start_button = QPushButton("Start")
        self.start_button.setObjectName("startButton")
        self.start_button.setCheckable(True)
        self.start_button.clicked.connect(self.start_stop_button_method)
        action_buttons.addWidget(self.start_button)

        self.reset_button = QPushButton("Reset")
        self.reset_button.setObjectName("resetButton")
        self.reset_button.clicked.connect(self.reset_simulation)
        action_buttons.addWidget(self.reset_button)

        self.graphs_button = QPushButton("Graphs")
        self.graphs_button.setObjectName("graphsButton")
        self.graphs_button.clicked.connect(self.open_graph_window)
        action_buttons.addWidget(self.graphs_button)

        self.about_button = QPushButton("About")
        self.about_button.setObjectName("aboutButton")
        self.about_button.clicked.connect(self.open_about_window)
        action_buttons.addWidget(self.about_button)

        self.auto_stop_checkbox = QCheckBox("Auto-stop at equilibrium")
        self.auto_stop_checkbox.setChecked(True)
        action_buttons.addWidget(
            self.auto_stop_checkbox, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        controls_row.addLayout(action_buttons, 1)

        body_2_parameters = QGridLayout()
        body_2_parameters.setSpacing(10)

        self.body_2_material = QComboBox()
        self.body_2_material.addItems(
            ["Custom", "Copper", "Iron", "Glass", "Aluminum", "Water"]
        )
        self.body_2_material.currentTextChanged.connect(self.right_material_changed)
        body_2_material_label = QLabel("Material")
        body_2_parameters.addWidget(self.body_2_material, 0, 0)
        body_2_parameters.addWidget(body_2_material_label, 0, 1)

        self.body_2_temperature = QDoubleSpinBox()
        self.body_2_temperature.setRange(0.0, 200.0)
        self.body_2_temperature.setValue(0.0)
        self.body_2_temperature.setDecimals(1)
        self.body_2_temperature.setSuffix(" °C")
        self.body_2_temperature.setReadOnly(True)
        body_2_temperature_label = QLabel("Temp.")
        body_2_parameters.addWidget(self.body_2_temperature, 1, 0)
        body_2_parameters.addWidget(body_2_temperature_label, 1, 1)

        self.body_2_mass = QDoubleSpinBox()
        self.body_2_mass.setRange(0.1, 1000.0)
        self.body_2_mass.setValue(10.00)
        self.body_2_mass.setDecimals(2)
        self.body_2_mass.setSuffix(" kg")
        body_2_mass_label = QLabel("Mass")
        body_2_parameters.addWidget(self.body_2_mass, 2, 0)
        body_2_parameters.addWidget(body_2_mass_label, 2, 1)

        self.body_2_heat_capacity = QDoubleSpinBox()
        self.body_2_heat_capacity.setRange(0.01, 100.0)
        self.body_2_heat_capacity.setValue(0.40)
        self.body_2_heat_capacity.setDecimals(2)
        self.body_2_heat_capacity.setSuffix(" J/kg°C")
        self.body_2_heat_capacity.valueChanged.connect(
            self.right_heat_capacity_changed
        )
        body_2_heat_capacity_label = QLabel("H. Cap.")
        body_2_parameters.addWidget(self.body_2_heat_capacity, 3, 0)
        body_2_parameters.addWidget(body_2_heat_capacity_label, 3, 1)
        controls_row.addLayout(body_2_parameters, 1)
        main_layout.addLayout(controls_row)

        self.status_label = QLabel("Ready — adjust parameters or select materials")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.status_label)

        self.setLayout(main_layout)

    def get_material_heat_capacity(self, material_name):
        if material_name == "Copper":
            return 0.39
        elif material_name == "Iron":
            return 0.45
        elif material_name == "Glass":
            return 0.84
        elif material_name == "Aluminum":
            return 0.90
        elif material_name == "Water":
            return 4.18
        return None

    def left_material_changed(self):
        material = self.body_1_material.currentText()
        value = self.get_material_heat_capacity(material)
        if value is not None:
            self.body_1_heat_capacity.setValue(value)

    def right_material_changed(self):
        material = self.body_2_material.currentText()
        value = self.get_material_heat_capacity(material)
        if value is not None:
            self.body_2_heat_capacity.setValue(value)

    def left_heat_capacity_changed(self):
        material = self.body_1_material.currentText()
        preset_value = self.get_material_heat_capacity(material)
        if preset_value is not None:
            if round(self.body_1_heat_capacity.value(), 2) != preset_value:
                self.body_1_material.setCurrentText("Custom")

    def right_heat_capacity_changed(self):
        material = self.body_2_material.currentText()
        preset_value = self.get_material_heat_capacity(material)
        if preset_value is not None:
            if round(self.body_2_heat_capacity.value(), 2) != preset_value:
                self.body_2_material.setCurrentText("Custom")

    def update_bridge_display(self):
        t1 = self.body_1_temperature.value()
        t2 = self.body_2_temperature.value()
        sigma = self.conductivity_input.value()
        heat_rate = sigma * (t1 - t2)

        if abs(t1 - t2) < 0.05:
            self.bridge_label.setText("=")
        elif t1 > t2:
            self.bridge_label.setText("→")
        else:
            self.bridge_label.setText("←")

        self.heat_flow_label.setText(f"Heat Flow: {abs(heat_rate):.1f} W")

    def left_temperature_changed(self):
        temp = self.body_1_slider.value()
        self.body_1_temperature.setValue(temp)
        red = int(temp * 255 / 200)
        self.body_1_visual.setStyleSheet(
            f"background-color: rgb({red}, 0, 0); border-radius: 14px; "
            "border: 2px solid #d6c5b3;"
        )
        self.update_bridge_display()

    def right_temperature_changed(self):
        temp = self.body_2_slider.value()
        self.body_2_temperature.setValue(temp)
        red = int(temp * 255 / 200)
        self.body_2_visual.setStyleSheet(
            f"background-color: rgb({red}, 0, 0); border-radius: 14px; "
            "border: 2px solid #d6c5b3;"
        )
        self.update_bridge_display()

    def set_controls_enabled(self, enabled):
        self.body_1_slider.setEnabled(enabled)
        self.body_2_slider.setEnabled(enabled)
        self.body_1_material.setEnabled(enabled)
        self.body_2_material.setEnabled(enabled)
        self.body_1_mass.setEnabled(enabled)
        self.body_1_heat_capacity.setEnabled(enabled)
        self.body_2_mass.setEnabled(enabled)
        self.body_2_heat_capacity.setEnabled(enabled)
        self.conductivity_input.setEnabled(enabled)
        self.reset_button.setEnabled(enabled)

    def start_stop_button_method(self):
        if self.start_button.isChecked():
            self.start_button.setText("Stop")
            self.status_label.setText("Simulation running...")

            m1 = self.body_1_mass.value()
            c1 = self.body_1_heat_capacity.value()
            t1 = self.body_1_temperature.value()

            m2 = self.body_2_mass.value()
            c2 = self.body_2_heat_capacity.value()
            t2 = self.body_2_temperature.value()

            self.body1 = Body(m1, c1, t1)
            self.body2 = Body(m2, c2, t2)

            self.current_time = 0.0
            self.time_history = [0.0]
            self.body1_temp_history = [t1]
            self.body2_temp_history = [t2]

            self.set_controls_enabled(False)
            self.timer.start(int(self.dt * 1000))
        else:
            self.timer.stop()
            self.start_button.setText("Start")
            self.set_controls_enabled(True)
            self.status_label.setText(
                f"Paused at t = {self.current_time:.1f} s"
            )

    def reset_simulation(self):
        self.timer.stop()
        self.start_button.setChecked(False)
        self.start_button.setText("Start")
        self.set_controls_enabled(True)

        self.body_1_slider.setValue(200)
        self.body_2_slider.setValue(0)
        self.body_1_temperature.setValue(200.0)
        self.body_2_temperature.setValue(0.0)
        self.body_1_material.setCurrentText("Custom")
        self.body_2_material.setCurrentText("Custom")
        self.body_1_mass.setValue(10.00)
        self.body_2_mass.setValue(10.00)
        self.body_1_heat_capacity.setValue(0.40)
        self.body_2_heat_capacity.setValue(0.40)
        self.conductivity_input.setValue(1.00)

        self.current_time = 0.0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        self.update_bridge_display()
        self.status_label.setText("Reset to default values")

    def timer_method(self):
        sigma = self.conductivity_input.value()
        t1 = self.body1.temperature
        t2 = self.body2.temperature

        i1 = sigma * (t2 - t1)
        i2 = sigma * (t1 - t2)

        dq1 = i1 * self.dt
        dq2 = i2 * self.dt

        new_t1 = self.body1.add_heat(dq1)
        new_t2 = self.body2.add_heat(dq2)

        self.current_time = self.current_time + self.dt
        self.time_history.append(self.current_time)
        self.body1_temp_history.append(new_t1)
        self.body2_temp_history.append(new_t2)

        self.body_1_slider.setValue(int(round(new_t1)))
        self.body_2_slider.setValue(int(round(new_t2)))

        self.body_1_temperature.setValue(new_t1)
        self.body_2_temperature.setValue(new_t2)

        red1 = int(new_t1 * 255 / 200)
        if red1 < 0:
            red1 = 0
        if red1 > 255:
            red1 = 255

        red2 = int(new_t2 * 255 / 200)
        if red2 < 0:
            red2 = 0
        if red2 > 255:
            red2 = 255

        self.body_1_visual.setStyleSheet(
            f"background-color: rgb({red1}, 0, 0); border-radius: 14px; "
            "border: 2px solid #d6c5b3;"
        )
        self.body_2_visual.setStyleSheet(
            f"background-color: rgb({red2}, 0, 0); border-radius: 14px; "
            "border: 2px solid #d6c5b3;"
        )

        self.update_bridge_display()

        if self.auto_stop_checkbox.isChecked() and abs(new_t1 - new_t2) < 0.05:
            self.start_button.setChecked(False)
            self.start_stop_button_method()
            self.status_label.setText(
                f"Equilibrium reached at {new_t1:.1f} °C (t = {self.current_time:.1f} s)"
            )

    def open_about_window(self):
        self.about_window.show()

    def open_graph_window(self):
        self.graph_window.show()

    def closeEvent(self, event):
        self.timer.stop()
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