from socket import *
from _thread import start_new_thread

def caseConvThread(connectionSocket):
	clientRequest = connectionSocket.recv(1024)
	print("New client connected!")

	while clientRequest:
		sentence = clientRequest.decode("ascii")
		print(f"Received from client: {sentence}")

		capitalizedSentence = sentence.upper()

		connectionSocket.send(capitalizedSentence.encode("ascii"))
		print(f"Sent back: {capitalizedSentence}")

		clientRequest = connectionSocket.recv(1024)

	print("Client disconnected")
	connectionSocket.close()

def main():
	serverPort = 22222
	serverSocket = socket(AF_INET, SOCK_STREAM)
	serverSocket.bind(("", serverPort))
	serverSocket.listen(5)
	print("The server is reaedy to receive requests")

	while True:
		connectSocket, addr = serverSocket.accept()
		print(f"Accepted connection from {addr}")
		start_new_thread(caseConvThread, (connectSocket,))

if __name__ == "__main__":
	main()
