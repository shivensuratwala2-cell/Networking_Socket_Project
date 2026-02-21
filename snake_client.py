import socket
import threading

# Replace with the Server PC's IPv4 address
SERVER_IP = '192.168.2.105' 
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, PORT))

def receive_messages():
    while True:
        try:
            print("\n" + client.recv(1024).decode('utf-8'))
        except:
            print("Disconnected.")
            break

# Thread to listen for other players' moves/chats while you type
threading.Thread(target=receive_messages, daemon=True).start()

print("CONTROLS: w/a/s/d to move. Type 'CHAT:message' to talk.")
while True:
    cmd = input("Enter command: ")
    client.send(cmd.encode('utf-8'))
