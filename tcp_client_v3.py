from socket import *

serverName = "localhost"
serverPort = 22222

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

print("Connected to server. Type messages or 'quit' to exit.")

while True:
	sentence = input("Enter lowercase sentence: ")
	
	if sentence.lower() == "quit":
		print("Closing connection.")
		clientSocket.close()
		break

	clientSocket.send(sentence.encode("ascii"))

	modifiedSentence = clientSocket.recv(1024).decode("ascii")
	print(f"From server: {modifiedSentence}")
