from aqt import mw
from aqt.qt import (QAction, QComboBox, QDialog, QHBoxLayout, QLabel,
                    QLineEdit, QPushButton, QSpinBox, QVBoxLayout)

from infrastructure.extras.opendb_categories import category_id_lookup


class TriviaDeckGeneratorDialog(QDialog):
    def __init__(self, service, parent=None):
        super().__init__(parent or mw)
        self.service = service
        self.setWindowTitle("Trivia Deck Generator")
        self.setMinimumWidth(420)
        self.setModal(True)

        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setSpacing(12)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # --- Number of Questions ---
        self.question_count_label = QLabel("Number of Questions")
        self.question_count_input = QSpinBox()
        self.question_count_input.setRange(1, 50)
        self.question_count_input.setValue(10)
        self.question_count_input.setFixedHeight(36)

        # --- Category Dropdown ---
        self.category_label = QLabel("Category")
        self.category_input = QComboBox()
        self.category_input.addItems(category_id_lookup.keys())
        self.category_input.setFixedHeight(36)

        # --- Custom Text ---
        self.custom_text_label = QLabel("Custom Text")
        self.custom_text_input = QLineEdit()
        self.custom_text_input.setPlaceholderText("Enter any text...")
        self.custom_text_input.setFixedHeight(36)

        # --- Button Row ---
        button_layout = QHBoxLayout()
        self.submit_button = QPushButton("Submit")
        self.submit_button.setFixedHeight(40)
        self.submit_button.clicked.connect(self.on_submit)

        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.setFixedHeight(40)
        self.cancel_button.clicked.connect(self.on_cancel)

        button_layout.addWidget(self.submit_button)
        button_layout.addWidget(self.cancel_button)

        # --- Assemble Layout ---
        main_layout.addWidget(self.question_count_label)
        main_layout.addWidget(self.question_count_input)
        main_layout.addWidget(self.category_label)
        main_layout.addWidget(self.category_input)
        main_layout.addWidget(self.custom_text_label)
        main_layout.addWidget(self.custom_text_input)
        main_layout.addSpacing(10)
        main_layout.addLayout(button_layout)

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

            QSpinBox, QComboBox, QLineEdit {
                background-color: #313244;
                border: 1px solid #45475a;
                border-radius: 8px;
                padding: 6px;
                color: #f5f5f5;
                font-size: 13px;
            }

            QSpinBox:focus, QComboBox:focus, QLineEdit:focus {
                border: 1px solid #89b4fa;
            }

            QComboBox::drop-down {
                border: none;
            }

            QComboBox QAbstractItemView {
                background-color: #313244;
                color: #f5f5f5;
                selection-background-color: #45475a;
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

            #cancel_button {
                background-color: #45475a;
                color: #cdd6f4;
            }

            #cancel_button:hover {
                background-color: #585b70;
            }
        """)
        self.cancel_button.setObjectName("cancel_button")

    def on_submit(self):
        from aqt.utils import showInfo, showCritical
        question_count = self.question_count_input.value()
        category = self.category_input.currentText()

        try:
            deck_name = self.service.fetch_and_save(question_count, category)
            showInfo(f"Deck '{deck_name}' added to your collection.")
            self.accept()
        except Exception as e:
            showCritical(f"Failed to generate deck:\n{e}")

    def on_cancel(self):
        self.reject()


def open_trivia_deck_generator(service):
    dialog = TriviaDeckGeneratorDialog(service, mw)
    dialog.exec()


def setup(service):
    action = QAction("Trivia Deck Generator", mw)
    action.triggered.connect(lambda: open_trivia_deck_generator(service))
    mw.form.menuTools.addAction(action)
