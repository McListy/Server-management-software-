from server import Server, ServerStatus
from server_manager import ServerManager

def main():
    manager = ServerManager()
    manager.add_server("Server One", "Game A", 8080, ServerStatus.STOPPED, 2048, 1)
    manager.add_server("Server Two", "Game B", 9090, ServerStatus.STOPPED, 4096, 2)
    manager.add_server("Server Three", "Game C", 7070, ServerStatus.STOPPED, 2048, 1)
    manager.add_server("Server Four", "Game D", 8080, ServerStatus.STOPPED, 2048, 1)  # This should raise an error due to port conflict

    manager.list_servers()

if __name__ == "__main__":
    main()

