import paramiko
import socket
import threading
from PyQt5.QtCore import QThread, pyqtSignal

class SSHTunnel:
    def __init__(self, ssh_client, remote_host, remote_port, local_port=None):
        self.ssh_client = ssh_client
        self.remote_host = remote_host
        self.remote_port = remote_port
        self.local_port = local_port or remote_port
        self.transport = None
        self.server_socket = None
        self.running = False
    
    def start(self):
        try:
            self.transport = self.ssh_client.get_transport()
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind(('localhost', self.local_port))
            self.server_socket.listen(5)
            
            self.running = True
            threading.Thread(target=self._accept_connections, daemon=True).start()
            return True
        except Exception as e:
            raise Exception(f"Failed to start tunnel: {str(e)}")
    
    def _accept_connections(self):
        while self.running:
            try:
                client_socket, addr = self.server_socket.accept()
                threading.Thread(
                    target=self._forward_traffic,
                    args=(client_socket,),
                    daemon=True
                ).start()
            except:
                break
    
    def _forward_traffic(self, client_socket):
        try:
            remote_socket = self.transport.open_session()
            remote_socket.exec_command(f'nc {self.remote_host} {self.remote_port}')
            
            def forward(src, dst):
                while self.running:
                    try:
                        data = src.recv(1024)
                        if not data:
                            break
                        dst.send(data)
                    except:
                        break
            
            t1 = threading.Thread(target=forward, args=(client_socket, remote_socket), daemon=True)
            t2 = threading.Thread(target=forward, args=(remote_socket, client_socket), daemon=True)
            
            t1.start()
            t2.start()
            t1.join()
            t2.join()
        except Exception as e:
            print(f"Forwarding error: {str(e)}")
        finally:
            client_socket.close()
    
    def stop(self):
        self.running = False
        if self.server_socket:
            self.server_socket.close()

class TunnelWorker(QThread):
    started = pyqtSignal(bool, str)
    stopped = pyqtSignal()
    
    def __init__(self, tunnel):
        super().__init__()
        self.tunnel = tunnel
    
    def run(self):
        try:
            self.tunnel.start()
            self.started.emit(True, f"Tunnel started on localhost:{self.tunnel.local_port}")
        except Exception as e:
            self.started.emit(False, str(e))
    
    def stop(self):
        self.tunnel.stop()
        self.stopped.emit()
