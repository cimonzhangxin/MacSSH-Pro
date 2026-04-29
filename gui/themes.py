import json
import os

THEMES = {
    'dark': {
        'name': 'Dark',
        'stylesheet': '''
            QMainWindow, QWidget { background-color: #1e1e1e; color: #ffffff; }
            QTabWidget::pane { border: 1px solid #3d3d3d; }
            QTabBar::tab { background-color: #2d2d2d; color: #ffffff; padding: 5px; border: 1px solid #3d3d3d; }
            QTabBar::tab:selected { background-color: #0066cc; }
            QPushButton { background-color: #0066cc; color: #ffffff; border: none; border-radius: 4px; padding: 5px; }
            QPushButton:hover { background-color: #0052a3; }
            QLineEdit, QTextEdit { background-color: #2d2d2d; color: #ffffff; border: 1px solid #3d3d3d; border-radius: 4px; padding: 5px; }
            QTableWidget { background-color: #2d2d2d; gridline-color: #3d3d3d; }
            QTableWidget::item { background-color: #2d2d2d; color: #ffffff; padding: 5px; }
            QTableWidget::item:selected { background-color: #0066cc; }
            QListWidget { background-color: #2d2d2d; color: #ffffff; }
            QListWidget::item:selected { background-color: #0066cc; }
        '''
    },
    'light': {
        'name': 'Light',
        'stylesheet': '''
            QMainWindow, QWidget { background-color: #ffffff; color: #000000; }
            QTabWidget::pane { border: 1px solid #d0d0d0; }
            QTabBar::tab { background-color: #f0f0f0; color: #000000; padding: 5px; border: 1px solid #d0d0d0; }
            QTabBar::tab:selected { background-color: #0066cc; color: #ffffff; }
            QPushButton { background-color: #0066cc; color: #ffffff; border: none; border-radius: 4px; padding: 5px; }
            QPushButton:hover { background-color: #0052a3; }
            QLineEdit, QTextEdit { background-color: #ffffff; color: #000000; border: 1px solid #d0d0d0; border-radius: 4px; padding: 5px; }
            QTableWidget { background-color: #ffffff; gridline-color: #d0d0d0; }
            QTableWidget::item { background-color: #ffffff; color: #000000; padding: 5px; }
            QTableWidget::item:selected { background-color: #0066cc; color: #ffffff; }
            QListWidget { background-color: #ffffff; color: #000000; }
            QListWidget::item:selected { background-color: #0066cc; color: #ffffff; }
        '''
    },
    'monokai': {
        'name': 'Monokai',
        'stylesheet': '''
            QMainWindow, QWidget { background-color: #272822; color: #f8f8f2; }
            QTabWidget::pane { border: 1px solid #3e3d32; }
            QTabBar::tab { background-color: #3e3d32; color: #f8f8f2; padding: 5px; }
            QTabBar::tab:selected { background-color: #66d9ef; color: #272822; }
            QPushButton { background-color: #66d9ef; color: #272822; border: none; border-radius: 4px; padding: 5px; }
            QPushButton:hover { background-color: #a1efe4; }
            QLineEdit, QTextEdit { background-color: #3e3d32; color: #f8f8f2; border: 1px solid #49483e; border-radius: 4px; }
            QTableWidget { background-color: #3e3d32; gridline-color: #49483e; }
            QTableWidget::item { background-color: #3e3d32; color: #f8f8f2; }
            QTableWidget::item:selected { background-color: #66d9ef; color: #272822; }
            QListWidget { background-color: #3e3d32; color: #f8f8f2; }
            QListWidget::item:selected { background-color: #66d9ef; color: #272822; }
        '''
    },
    'dracula': {
        'name': 'Dracula',
        'stylesheet': '''
            QMainWindow, QWidget { background-color: #282a36; color: #f8f8f2; }
            QTabWidget::pane { border: 1px solid #44475a; }
            QTabBar::tab { background-color: #44475a; color: #f8f8f2; padding: 5px; }
            QTabBar::tab:selected { background-color: #6272a4; }
            QPushButton { background-color: #6272a4; color: #f8f8f2; border: none; border-radius: 4px; padding: 5px; }
            QPushButton:hover { background-color: #bd93f9; }
            QLineEdit, QTextEdit { background-color: #44475a; color: #f8f8f2; border: 1px solid #6272a4; border-radius: 4px; }
            QTableWidget { background-color: #44475a; gridline-color: #6272a4; }
            QTableWidget::item { background-color: #44475a; color: #f8f8f2; }
            QTableWidget::item:selected { background-color: #6272a4; }
            QListWidget { background-color: #44475a; color: #f8f8f2; }
            QListWidget::item:selected { background-color: #6272a4; }
        '''
    }
}

class ThemeManager:
    def __init__(self, app):
        self.app = app
        self.current_theme = 'dark'
        self.load_theme()
    
    def load_theme(self):
        config_file = os.path.expanduser("~/.ssh_terminal/config.json")
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r') as f:
                    config = json.load(f)
                    self.current_theme = config.get('theme', 'dark')
            except:
                pass
    
    def save_theme(self):
        config_file = os.path.expanduser("~/.ssh_terminal/config.json")
        os.makedirs(os.path.dirname(config_file), exist_ok=True)
        config = {'theme': self.current_theme}
        with open(config_file, 'w') as f:
            json.dump(config, f)
    
    def apply_theme(self, theme_name):
        if theme_name in THEMES:
            self.current_theme = theme_name
            stylesheet = THEMES[theme_name]['stylesheet']
            if self.app:
                self.app.setStyleSheet(stylesheet)
            self.save_theme()
            return True
        return False
    
    def get_available_themes(self):
        return list(THEMES.keys())
    
    def get_theme_names(self):
        return {key: THEMES[key]['name'] for key in THEMES}
