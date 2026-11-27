
#----- A simple TCP client program in Python using send() function -----

import socket
clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

clientSocket.connect(("127.0.0.1",6667))

while True:
    data = "Hello Server!"
    # print(clientSocket.)
    # print(clientSocket.connect_ex(("127.0.0.1",6667)))
    clientSocket.send(data.encode())
