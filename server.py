import socket

#Crea el socket TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#Definir direccion IP y el Puerto
host = "127.0.0.1"
port = 5000

#Asociar el socket a la IP y PUERTO
server_socket.bind((host, port))

#poner servidor en modo escucha
server_socket.listen(5)
print("Servidor escuchando en", host, ":", port)