#importar libreiras 
import socket
import threading

#IP y PUERTO del servidor
host = "127.0.0.1"
port = 5000

#Crear socket 
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
