#importar libreiras 
import socket
import threading

#IP y PUERTO del servidor
host = "127.0.0.1"
port = 5000

#Crear socket 
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#conectarse al servidor
client_socket.connect((host, port))

print("Conectado al servidor")

#Funcion para recibir mensajes del servidor
def recibir_mensajes():
    while True:
        try:
            mensaje = client_socket.recv(1024)
            print(mensaje.decode())
        except:
            print("Desconectado del servidor")
            break

#hilo para recibir mensajes
hilo_recibir = threading.Thread(target=recibir_mensajes)
hilo_recibir.start()

#Enviar mensajes al servidor
while True:
    mensaje = input()
    client_socket.send(mensaje.encode())