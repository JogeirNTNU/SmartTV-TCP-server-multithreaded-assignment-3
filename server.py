"""
server.py
Main TCP server: accepts client connections and route to handler.
"""
import socket
from echo_command import EchoCommand
from version_command import VersionCommand
from client_handler import ClientHandler
from smarttv import SmartTV
from tv_on_command import TVOnCommand
from tv_off_command import TVOffCommand
from set_channel_command import SetChannelCommand
from get_channel_command import GetChannelCommand
from help_command import HelpCommand

def main():
  """
  Starts the TCP server, register commands, and handles multiple clients using thread.
  """

  # Get host and port with basic validation
  HOST = input("Select an ip-address to host the SmartTV on (or press ENTER for default): ")
  if HOST == "":
    HOST="127.0.0.1"
  
  while True:
    try:
      PORT = int(input("Select a port (0-65535): "))
      if 0 <= PORT <= 65535:
        break
      print("Error: Port must be between 0 and 65535. Try again.")
    except ValueError:
      print("Error: Port must be an integer. Try again.")

  #Register commands
  # create a shared SmartTV instance and commands that operate on it
  tv = SmartTV()
  commands={
    'version': VersionCommand(),
    'echo': EchoCommand(),
    'tv_on': TVOnCommand(tv),
    'tv_off': TVOffCommand(tv),
    'setchannel': SetChannelCommand(tv),
    'getchannel': GetChannelCommand(tv)
  }
  # Add help command after other commands are registered
  commands['help'] = HelpCommand(commands)

  with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Server running on {HOST}:{PORT}")
    while True:
      conn, addr = s.accept()
      print(f"Connected with {addr}")
      handler=ClientHandler(conn, addr, commands)
      handler.start()

if __name__=="__main__":
  main()