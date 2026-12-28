from rich import print
from enum import Enum

class ServerStatus(Enum):
    STOPPED = 0
    STARTED = 1

class Server:
    def __init__(self, id: int, name: str, game: str, port: int, status: ServerStatus = ServerStatus.STOPPED, ram_mb: int = 2048, cpu_limit: float = 2.0):
        self.id = id
        self.name = name
        self.game = game
        self.port = port
        self.status = status
        self.ram_mb = ram_mb
        self.cpu_limit = cpu_limit

    def __str__(self):
        return f"id: {self.id}\nname: {self.name}\ngame: {self.game}\nport: {self.port}\nstatus: {self.status}\nram_mb: {self.ram_mb}\ncpu_limit: {self.cpu_limit}\n----"

    def start(self):
        try:
            if self.status == ServerStatus.STOPPED:
                self.status = ServerStatus.STARTED
                print(f"[bold green]{self.name} started")
                return True
            else:
                print(f"[bold yellow]{self.name} is already running")
                return False
        except Exception as e:
            print(f"[bold red]Error starting server {self.name}: {e}")
            return False

    def stop(self):
        try:
            if self.status == ServerStatus.STARTED:
                self.status = ServerStatus.STOPPED
                print(f"[bold red]{self.name} stopped")
            return True
        except Exception as e:
            print(f"[bold red]Error stopping server {self.name}: {e}")
            return False

    def restart(self):
        try:
            if self.status == ServerStatus.STARTED:
                self.stop()
                self.start()
                print(f"[bold blue]{self.name} restarted")
                return True
            else:
                print(f"[bold yellow]{self.name} is not running")
                return False
        except Exception as e:
            print(f"[bold red]Error restarting server {self.name}: {e}")
            return False    