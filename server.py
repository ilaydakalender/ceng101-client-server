import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
address = ("127.0.0.1", 5000)
server_socket.bind(address)
server_socket.listen()
print("Sunucu 127.0.0.1:5000 adresinde dinliyor...")
connection, client_address = server_socket.accept()
print("Bağlantı geldi:", client_address)

message = "toplama sunucusuna hoş geldiniz"
connection.sendall(message.encode("utf-8"))

connection.sendall("Lütfen birinci sayıyı giriniz: ".encode("utf-8"))
number1 = int(connection.recv(1024).decode("utf-8"))

connection.sendall("Lütfen ikinci sayıyı giriniz: ".encode("utf-8"))
number2 = int(connection.recv(1024).decode("utf-8"))

total = number1 + number2
print(f"Gelen sayılar: {number1} ve {number2} -- Sonuç: {total}")
connection.sendall(f"Sonuç: {number1} + {number2} = {total}".encode("utf-8"))

connection.close()
server_socket.close()
print("Client bağlantısı kapandı.")