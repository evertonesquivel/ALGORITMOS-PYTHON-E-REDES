from socket import * 
serverName = 'localhost'
serverPort = 12000 
clientSocket = socket(AF_INET, SOCK_DGRAM)

message = input ('Entre ccom a sequencia de caracteres: ')

clientSocket.sendto(message.encode(),(serverName, serverPort))
modifiedMessage, serverAddres = clientSocket.recvfrom(4048)

print(modifiedMessage.decode())

clientSocket.close()
