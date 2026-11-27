import socket, pyttsx3
serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serverSocket.bind(("127.0.0.1",6667))
serverSocket.listen()

engine = pyttsx3.init()

(clientConnected, clientAddress) = serverSocket.accept()

while(True):

    print("Accepted a connection request from %s:%s"%(clientAddress[0], clientAddress[1]))

    dataFromClient = clientConnected.recv(1024)
    

    if not dataFromClient:
                break
    
    print(dataFromClient.decode())
    engine.say(dataFromClient)
    engine.runAndWait()