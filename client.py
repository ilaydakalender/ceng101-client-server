import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
adres = ("127.0.0.1", 5000)
client_socket.connect(adres)
print("Sunucuya bağlanıldı.")

mesaj = client_socket.recv(1024).decode("utf-8")
print("Sunucu:", mesaj)