import paramiko
import json
import os
from pathlib import Path

class SSHSession:
    def __init__(self, session_info):
        self.session_info = session_info
        self.client = None
        self.transport = None
    
    def connect(self, host, username, port=22, password=None, key_file=None):
        self.client = paramiko.SSHClient()
        self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        
        try:
            if key_file:
                self.client.connect(host, port=port, username=username, key_filename=key_file)
            elif password:
                self.client.connect(host, port=port, username=username, password=password)
            else:
                self.client.connect(host, port=port, username=username)
            self.transport = self.client.get_transport()
        except Exception as e:
            raise Exception(f"Failed to connect: {str(e)}")
    
    def execute_command(self, command):
        if not self.client:
            raise Exception("Not connected to server")
        
        stdin, stdout, stderr = self.client.exec_command(command)
        output = stdout.read().decode('utf-8')
        error = stderr.read().decode('utf-8')
        
        return output if output else error
    
    def disconnect(self):
        if self.client:
            self.client.close()

class SSHSessionManager:
    def __init__(self):
        self.sessions_file = os.path.expanduser("~/.ssh_terminal/sessions.json")
        self.sessions = {}
        self.load_sessions()
    
    def load_sessions(self):
        if os.path.exists(self.sessions_file):
            with open(self.sessions_file, 'r') as f:
                self.sessions = json.load(f)
    
    def save_sessions(self):
        os.makedirs(os.path.dirname(self.sessions_file), exist_ok=True)
        with open(self.sessions_file, 'w') as f:
            json.dump(self.sessions, f, indent=2)
    
    def add_session(self, host, username, port=22, name=None):
        if not name:
            name = f"{username}@{host}"
        
        self.sessions[name] = {
            'name': name,
            'host': host,
            'username': username,
            'port': port
        }
        self.save_sessions()
    
    def delete_session(self, name):
        if name in self.sessions:
            del self.sessions[name]
            self.save_sessions()
    
    def get_session(self, name):
        return self.sessions.get(name)
    
    def get_all_sessions(self):
        return list(self.sessions.values())
