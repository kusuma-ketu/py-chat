# client/gui_pyqt.py
import sys
import chatcontroller
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QScrollArea, QLineEdit, QPushButton

class ChatArea(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setWindowTitle("AI Chat")
        self.resize(400, 600)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)

        self.chat_container = QWidget()
        self.chat_layout = QVBoxLayout(self.chat_container)
        self.scroll.setWidget(self.chat_container)

class InputArea(QWidget):
    def __init__(self):
        super().__init__()
        self.input_field = QLineEdit()
        self.send_btn = QPushButton("Send")
        
        self.send_btn.clicked.connect(self.send_message)

        layout = QVBoxLayout(self)
        layout.addWidget(self.scroll)
        layout.addWidget(self.input_field)
        layout.addWidget(self.send_btn)

    def add_message(self, sender, text):
        bubble = QLabel(f"{sender}: {text}")
        bubble.setStyleSheet("background-color: lightblue; border-radius: 10px; padding: 5px;")
        self.chat_layout.addWidget(bubble)

    def send_message(self):
        user_text = self.input_field.text().strip()
        if not user_text:
            return
        self.add_message("You", user_text)
        self.input_field.clear()

        # fake bot reply for demo
        self.add_message("Bot", f"Echo: {user_text}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ChatWindow()
    window.show()
    sys.exit(app.exec_())
