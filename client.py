"""
client.py
TCP client for user to connect and communicate with the server
"""
import socket
import threading
import sys

def receive_messages(sock):
  """
  Continuously receive and print messages from server
  """
  while True:
    try:
      data = sock.recv(1024)
      if not data:
        break
      # Print message and a new prompt
      print(data.decode(), end="")
    except:
      break
  print("\nLost connection to server")
  sys.exit(0)

def main():
  """
  Connects to the server, sends user input and print responses.
  """
  HOST= input("Select address to connect to: ")

  while True:
    try:
      PORT = int(input("Select a port (0-65535): "))
      if 0 <= PORT <= 65535:
        break
      print("Error: Port must be between 0 and 65535. Try again.")
    except ValueError:
      print("Error: Port must be an integer. Try again.")
  

  with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST,PORT))
    # Start message receiver thread
    receiver = threading.Thread(target=receive_messages, args=(s,))
    receiver.daemon = True  # Thread will close when main thread exits
    receiver.start()
    
    # Main loop for sending messages
    try:
      while True:
        msg = input(">")
        if msg.lower() in ('quit', 'exit', 'disconnect'):
          print("Disconnecting from server...")
          break
        s.sendall((msg+'\n').encode())
    except KeyboardInterrupt:
      print("\nDisconnecting from server...")


if __name__=="__main__":
  main()