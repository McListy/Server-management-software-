from server import Server
from server import ServerStatus
from rich import print

class ServerManager:
    # constuctor
    def __init__(self):
        # dict of id -> server
        self.servers = {} 
       
        # set of used ports
        self.used_ports = set() 
        
        # start id at 1 
        self.id = 1 

    # Add a server to the manager
    def add_server(self, name, game, port, status= ServerStatus.STOPPED, ram_mb=2048, cpu_limit=2.0):
        try:
            if port in self.used_ports:
                raise ValueError(f"[bold red]Port {port} is already in use.")
        
            server = Server(self.id, name, game, port, status, ram_mb, cpu_limit)
            self.servers[self.id] = server
            self.used_ports.add(port)
            self.id += 1
        
            return True
        except ValueError as e:
            print(f"[bold red]Error adding server: {e}")
            return False

    # Remove a server from the manager
    def remove_server(self, id):
        try:
            server = self.servers.pop(id)
            self.used_ports.remove(server.port)
            print(f"[bold red]Server {server.name} removed.")
            return True
        except KeyError:
            print(f"[bold red]Server with id {id} does not exist.")
            return False

    # Get a server by id
    def get_server(self, id):
        try:
            return self.servers[id]
        except KeyError:
            print(f"[bold red]Server with id {id} does not exist.")
            return None

    # List all servers
    def list_servers(self):
        if not self.servers:
            print("No servers available.")
            return
        
        for server in self.servers.values():
            print(server)