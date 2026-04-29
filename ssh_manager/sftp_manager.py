import pysftp
import os
from pathlib import Path
from PyQt5.QtCore import QThread, pyqtSignal
from datetime import datetime

class SFTPSession:
    def __init__(self, ssh_client, session_info):
        self.ssh_client = ssh_client
        self.session_info = session_info
        self.sftp_client = None
        
    def connect(self):
        try:
            self.sftp_client = self.ssh_client.open_sftp()
            return True
        except Exception as e:
            raise Exception(f"SFTP connection failed: {str(e)}")
    
    def list_files(self, remote_path='.'):
        try:
            files = []
            for item in self.sftp_client.listdir_attr(remote_path):
                files.append({
                    'name': item.filename,
                    'size': item.st_size,
                    'is_dir': False if item.st_mode else True,
                    'modified': datetime.fromtimestamp(item.st_mtime),
                    'permissions': oct(item.st_mode)[-3:],
                    'path': f"{remote_path}/{item.filename}"
                })
            return sorted(files, key=lambda x: (not x['is_dir'], x['name']))
        except Exception as e:
            raise Exception(f"Failed to list files: {str(e)}")
    
    def download_file(self, remote_path, local_path):
        try:
            self.sftp_client.get(remote_path, local_path)
            return True
        except Exception as e:
            raise Exception(f"Download failed: {str(e)}")
    
    def upload_file(self, local_path, remote_path):
        try:
            self.sftp_client.put(local_path, remote_path)
            return True
        except Exception as e:
            raise Exception(f"Upload failed: {str(e)}")
    
    def delete_file(self, remote_path):
        try:
            self.sftp_client.remove(remote_path)
            return True
        except Exception as e:
            raise Exception(f"Delete failed: {str(e)}")
    
    def create_directory(self, remote_path):
        try:
            self.sftp_client.mkdir(remote_path)
            return True
        except Exception as e:
            raise Exception(f"Create directory failed: {str(e)}")
    
    def disconnect(self):
        if self.sftp_client:
            self.sftp_client.close()

class FileTransferWorker(QThread):
    progress = pyqtSignal(int)
    finished = pyqtSignal(bool, str)
    
    def __init__(self, operation, sftp_session, source, destination):
        super().__init__()
        self.operation = operation
        self.sftp_session = sftp_session
        self.source = source
        self.destination = destination
    
    def run(self):
        try:
            if self.operation == 'upload':
                self.sftp_session.upload_file(self.source, self.destination)
            elif self.operation == 'download':
                self.sftp_session.download_file(self.source, self.destination)
            
            self.progress.emit(100)
            self.finished.emit(True, f"{self.operation.capitalize()} completed successfully")
        except Exception as e:
            self.finished.emit(False, str(e))
