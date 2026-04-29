from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTabWidget, QPushButton, QMessageBox, QSplitter, QListWidget, QInputDialog
)
from PyQt5.QtCore import Qt
from gui.terminal_tab import TerminalTab
from gui.themes import ThemeManager
from ssh_manager.session import SSHSessionManager, SSHSession

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MacSSH-Pro")
        self.setGeometry(100, 100, 1400, 900)
        
        self.session_manager = SSHSessionManager()
        self.theme_manager = ThemeManager(None)
        self.current_session = None
        self.current_ssh_client = None
        
        self.init_ui()
    
    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QHBoxLayout()
        
        # Left panel
        left_widget = QWidget()
        left_layout = QVBoxLayout()
        
        self.sessions_list = QListWidget()
        self.sessions_list.itemDoubleClicked.connect(self.__connect_session)
        left_layout.addWidget(self.sessions_list)
        
        btn_layout = QVBoxLayout()
        btn_new = QPushButton("New Session")
        btn_new.clicked.connect(self.__new_session)
        btn_layout.addWidget(btn_new)
        
        btn_delete = QPushButton("Delete")
        btn_delete.clicked.connect(self.__delete_session)
        btn_layout.addWidget(btn_delete)
        
        left_layout.addLayout(btn_layout)
        left_widget.setLayout(left_layout)
        left_widget.setMaximumWidth(250)
        
        # Right panel
        self.tabs = QTabWidget()
        
        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(left_widget)
        splitter.addWidget(self.tabs)
        splitter.setSizes([250, 1150])
        
        layout.addWidget(splitter)
        central_widget.setLayout(layout)
        
        self.__refresh_sessions_list()
    
    def __connect_session(self, item):
        session_name = item.text()
        session = self.session_manager.get_session(session_name)
        
        if session:
            try:
                ssh_session = SSHSession(session)
                ssh_session.connect(session['host'], session['username'], session['port'])
                
                self.current_session = session
                self.current_ssh_client = ssh_session.client
                
                terminal_tab = TerminalTab(session)
                self.tabs.addTab(terminal_tab, session_name)
                self.tabs.setCurrentWidget(terminal_tab)
                
            except Exception as e:
                QMessageBox.critical(self, "Connection Error", str(e))
    
    def __new_session(self):
        host, ok = QInputDialog.getText(self, "New Session", "Host/IP:")
        if ok and host:
            username, ok = QInputDialog.getText(self, "New Session", "Username:", text="root")
            if ok and username:
                port, ok = QInputDialog.getText(self, "New Session", "Port:", text="22")
                if ok and port:
                    self.session_manager.add_session(host, username, int(port))
                    self.__refresh_sessions_list()
    
    def __delete_session(self):
        item = self.sessions_list.currentItem()
        if item:
            reply = QMessageBox.question(self, "Confirm", f"Delete {item.text()}?")
            if reply == QMessageBox.Yes:
                self.session_manager.delete_session(item.text())
                self.__refresh_sessions_list()
    
    def __refresh_sessions_list(self):
        self.sessions_list.clear()
        for session in self.session_manager.get_all_sessions():
            self.sessions_list.addItem(session['name'])
