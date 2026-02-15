import socket
import threading

# Connect to server
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5555))

name = input("Enter your name: ")

# Receive messages
def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            print(message)
        except:
            print("Disconnected from server.")
            client.close()
            break

# Send messages
def send():
    while True:
        message = input()
        full_message = f"{name}: {message}"
        client.send(full_message.encode())

# Start threads
receive_thread = threading.Thread(target=receive)
receive_thread.start()

send_thread = threading.Thread(target=send)
send_thread.start()
