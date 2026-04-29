#!/usr/bin/env python3
"""
SSH Terminal Client for macOS
Main entry point for the application
"""

import sys
from PyQt5.QtWidgets import QApplication
from gui.main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("MacSSH-Pro")
    app.setApplicationVersion("2.0.0")
    
    window = MainWindow()
    window.app = app
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
