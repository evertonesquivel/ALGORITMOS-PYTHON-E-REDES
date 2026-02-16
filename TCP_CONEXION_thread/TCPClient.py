from socket import*

serverName = 'localhost'

serverPort = 12000

clientSocket =  socket(AF_INET, SOCK_STREAM)

clientSocket.connect((serverName, serverPort))

sentence = input ("Entre com a sequência de caracteres : ")

clientSocket.send(sentence.encode())

modifiedSentence = clientSocket.recv(1024)
print("Resultado : ", modifiedSentence.decode())

clientSocket.close()
