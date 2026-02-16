from socket import*
from threading import* 

def thread_client (connectionSocket, addr):
    print (f"Conexão estabelecida com {addr}")
    sentence = connectionSocket.recv(1024).decode()
    capitalizedSentence = sentence.upper()
    connectionSocket.send(capitalizedSentence.encode())
    connectionSocket.close()
    print(f"Conexão encerrada com {addr}")

serverPort = 12000

serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind(('', serverPort))

serverSocket.listen(5)

print("O servidor está pronto e rodando com thread")

while True: 
    connectionSocket, addr = serverSocket.accept()
    
    client_handler = Thread(target=thread_client, args=(connectionSocket, addr))
    client_handler.start()
     
    # sentence = connectionSocket.recv(1024).decode()
    
    # capitalizedSentence = sentence.upper()
    # connectionSocket.send(capitalizedSentence.encode())
    
    # connectionSocket.close()