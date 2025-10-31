"""
client_handle.py
Defines the ClientHandler class to manage client connection in threads.
"""

import threading
from typing import Dict, List
from command import Command

class ClientHandler(threading.Thread):
  """
  Handles a single client connection.
  Attributes
  conn:socket.socket
    The client socket connection.
  addr.tuple
    The client address.
  commands:Dict[str, Command]
    Mapping of command names to Command objects.
  clients:List[ClientHandler]
    List of all connected clients for broadcasting
  Methods
  run()
    Main thread method to interact with the client.
  broadcast()
    Send message to all other connected clients
  """

  # Class variable to track all connected clients
  _clients: List['ClientHandler'] = []
  _clients_lock = threading.Lock()

  def __init__(self, conn, addr, commands:Dict[str, Command]):
    super().__init__()
    self.conn = conn
    self.addr = addr
    self.commands = commands
    # Add this client to connected clients list
    with ClientHandler._clients_lock:
      ClientHandler._clients.append(self)

  @classmethod
  def broadcast_to_others(cls, sender: 'ClientHandler', message: str):
    """
    Send a message to all clients except the sender.
    Only broadcasts if message is not empty.
    """
    if not message.strip():  # Skip if message is empty or just whitespace
      return
      
    with cls._clients_lock:
      for client in cls._clients:
        if client != sender:
          try:
            client.conn.sendall(f"\n{message}\n>".encode())
          except:
            pass  # Ignore failed sends

  def cleanup(self):
    """Remove this client from the clients list and print to server console"""
    with ClientHandler._clients_lock:
      if self in ClientHandler._clients:
        ClientHandler._clients.remove(self)
        print(f"Client {self.addr} has disconnected")

  def run(self):
    """
    Handles the client session: receives requests, process commands, and sends responses until the
    client disconnects.
    """
    try:
      with self.conn:
        print(f"Client {self.addr} has connected")
        self.conn.sendall(b"Welcome to the server!\n")
        while True:
          try:
            data = self.conn.recv(1024)
            if not data:
              break
            request = data.decode().strip()
            if not request:
              continue
            parts = request.split()
            cmd, args = parts[0].lower(), parts[1:]
            if cmd in self.commands:
              response = self.commands[cmd].execute(args)
              # Command might return a tuple of (response, broadcast_message)
              if isinstance(response, tuple):
                response, broadcast_msg = response
                self.broadcast_to_others(self, broadcast_msg)
            else:
              response = "Error: Unknown command."
            # always send the computed response back to the client
            self.conn.sendall((response+'\n').encode())
          except Exception as e:
            self.conn.sendall(f"Error:{e}\n".encode())
    finally:
      self.cleanup()