import subprocess
import os
from PyQt5.QtCore import QThread, pyqtSignal

class X11Manager:
    def __init__(self, ssh_client, session_info):
        self.ssh_client = ssh_client
        self.session_info = session_info
        self.x11_enabled = False
    
    def enable_x11_forwarding(self):
        self.x11_enabled = True
        return True
    
    def disable_x11_forwarding(self):
        self.x11_enabled = False
        return True
    
    def is_x11_available(self):
        return self._check_xquartz() or self._check_x11()
    
    def _check_xquartz(self):
        try:
            result = subprocess.run(['which', 'xquartz'], capture_output=True)
            return result.returncode == 0
        except:
            return False
    
    def _check_x11(self):
        try:
            result = subprocess.run(['which', 'X'], capture_output=True)
            return result.returncode == 0
        except:
            return False
    
    def launch_x11_app(self, command):
        if not self.x11_enabled:
            raise Exception("X11 forwarding is not enabled")
        
        try:
            display = os.environ.get('DISPLAY', ':0')
            stdin, stdout, stderr = self.ssh_client.exec_command(
                f"DISPLAY={display} {command}",
                get_pty=False
            )
            output = stdout.read().decode('utf-8')
            error = stderr.read().decode('utf-8')
            return output if output else error
        except Exception as e:
            raise Exception(f"Failed to launch X11 app: {str(e)}")
    
    def test_x11_connection(self):
        try:
            stdin, stdout, stderr = self.ssh_client.exec_command("echo $DISPLAY")
            display = stdout.read().decode('utf-8').strip()
            return bool(display)
        except:
            return False

class X11Worker(QThread):
    started = pyqtSignal(bool, str)
    
    def __init__(self, x11_manager, command):
        super().__init__()
        self.x11_manager = x11_manager
        self.command = command
    
    def run(self):
        try:
            output = self.x11_manager.launch_x11_app(self.command)
            self.started.emit(True, f"Application launched: {output}")
        except Exception as e:
            self.started.emit(False, str(e))
