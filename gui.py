import sys
from PyQt5.QtWidgets import(
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox
)
app = QApplication(sys.argv)   # MUST be first

window = QWidget()
layout = QVBoxLayout()

label = QLabel("Hello User")
button = QPushButton("Click Me")

def show_msg():
    QMessageBox.information(window, "Hi", "Button clicked!")

button.clicked.connect(show_msg)

layout.addWidget(label)
layout.addWidget(button)

window.setLayout(layout)
window.show()

sys.exit(app.exec_())