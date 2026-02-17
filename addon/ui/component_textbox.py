from aqt import mw
from aqt.qt import (QDialog, QHBoxLayout, QLabel, QLineEdit, QPushButton,
                    QSpinBox, Qt, QTextEdit, QVBoxLayout, QWidget)


class ParameterInputDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent or mw)
        self.setWindowTitle("Parameter Input")
        self.setMinimumWidth(420)
        self.setModal(True)

        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setSpacing(12)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # --- Number Input 1 ---
        self.num1_label = QLabel("First Number")
        self.num1_input = QSpinBox()
        self.num1_input.setRange(-10_000_000, 10_000_000)
        self.num1_input.setFixedHeight(36)

        # --- Number Input 2 ---
        self.num2_label = QLabel("Second Number")
        self.num2_input = QSpinBox()
        self.num2_input.setRange(-10_000_000, 10_000_000)
        self.num2_input.setFixedHeight(36)

        # --- Text Input ---
        self.text_label = QLabel("Description")
        self.text_input = QTextEdit()
        self.text_input.setPlaceholderText("Enter additional details here...")
        self.text_input.setMinimumHeight(100)

        # --- Submit Button ---
        self.submit_button = QPushButton("Submit")
        self.submit_button.setFixedHeight(40)
        self.submit_button.clicked.connect(self.on_submit)

        # Add widgets to layout
        main_layout.addWidget(self.num1_label)
        main_layout.addWidget(self.num1_input)

        main_layout.addWidget(self.num2_label)
        main_layout.addWidget(self.num2_input)

        main_layout.addWidget(self.text_label)
        main_layout.addWidget(self.text_input)

        main_layout.addSpacing(10)
        main_layout.addWidget(self.submit_button)

        self.setLayout(main_layout)

    def apply_styles(self):
        self.setStyleSheet("""
            QDialog {
                background-color: #1e1e2e;
            }

            QLabel {
                font-size: 13px;
                font-weight: 600;
                color: #cdd6f4;
            }

            QSpinBox, QTextEdit {
                background-color: #313244;
                border: 1px solid #45475a;
                border-radius: 8px;
                padding: 6px;
                color: #f5f5f5;
                font-size: 13px;
            }

            QSpinBox:focus, QTextEdit:focus {
                border: 1px solid #89b4fa;
            }

            QPushButton {
                background-color: #89b4fa;
                border-radius: 8px;
                font-weight: bold;
                font-size: 14px;
                color: #1e1e2e;
            }

            QPushButton:hover {
                background-color: #74c7ec;
            }

            QPushButton:pressed {
                background-color: #539bf5;
            }
        """)

    def on_submit(self):
        value1 = self.num1_input.value()
        value2 = self.num2_input.value()
        text = self.text_input.toPlainText()

        print("Number 1:", value1)
        print("Number 2:", value2)
        print("Text:", text)

        self.accept()


# Function to launch dialog
def open_parameter_dialog():
    dialog = ParameterInputDialog(mw)
    dialog.exec()


# Add menu entry to test it
from aqt.qt import QAction


def setup():
    action = QAction("Open Parameter Dialog", mw)
    action.triggered.connect(open_parameter_dialog)
    mw.form.menuTools.addAction(action)

