import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
address = ("127.0.0.1", 5000)
client_socket.connect(address)
print("Sunucuya bağlanıldı.")

message = client_socket.recv(1024).decode("utf-8")
print("Server:", message)

request1 = client_socket.recv(1024).decode("utf-8")
print("Server: ",request1)
number1 = input(">")
client_socket.sendall(number1.encode("utf-8"))

request2 = client_socket.recv(1024).decode("utf-8")
print("Server: ", request2)
number2 = input(">")
client_socket.sendall(number2.encode("utf-8"))

result = client_socket.recv(1024).decode("utf-8")
print("Server: ", result)

client_socket.close()
print("Bağlantı kapatıldı. ")