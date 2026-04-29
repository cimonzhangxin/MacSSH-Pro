from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QLineEdit, QPushButton, QHBoxLayout
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtGui import QFont
from ssh_manager.session import SSHSession

class TerminalTab(QWidget):
    def __init__(self, session_info):
        super().__init__()
        self.session_info = session_info
        self.session = SSHSession(session_info)
        
        self.output = QTextEdit()
        self.input_field = QLineEdit()
        
        self.init_ui()
        self.connect_to_server()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        self.output.setReadOnly(True)
        self.output.setFont(QFont("Courier", 12))
        layout.addWidget(self.output)
        
        input_layout = QHBoxLayout()
        self.input_field.returnPressed.connect(self.send_command)
        input_layout.addWidget(self.input_field)
        
        btn_send = QPushButton("Send")
        btn_send.clicked.connect(self.send_command)
        input_layout.addWidget(btn_send)
        
        layout.addLayout(input_layout)
        self.setLayout(layout)
    
    def connect_to_server(self):
        try:
            self.session.connect(
                self.session_info['host'],
                self.session_info['username'],
                self.session_info['port']
            )
            self.output.append(f"Connected to {self.session_info['host']}\n")
        except Exception as e:
            self.output.append(f"Connection failed: {str(e)}\n")
    
    def send_command(self):
        command = self.input_field.text()
        if command:
            self.output.append(f"$ {command}")
            try:
                output = self.session.execute_command(command)
                self.output.append(output)
            except Exception as e:
                self.output.append(f"Error: {str(e)}")
            self.input_field.clear()
