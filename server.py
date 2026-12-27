# sunucu
import socket
#iletişi kurmk için socket nasıl oluştururuz
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# oluşturduğumuz socket nesnesini server_socket varı içinde saklıyoruz
# AF_INET: IPv4 adresleme ailesi.
# SOCK_STREAM: TCP bağlantısı.
adres = ("127.0.0.1", 5000)
server_socket.bind(adres)
server_socket.listen()
print("Sunucu 127.0.0.1:5000 adresinde dinliyor...")
connection, address = server_socket.accept()
print("Bağlantı geldi:", address)

mesaj = "toplama sunucusuna hoş geldiniz"
connection.send(mesaj.encode())