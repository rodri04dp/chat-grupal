import socket
import threading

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

#lista para guardar a los clientes
clientes []

#funcion para manejar cada cliente
def manejar_cliente(client_scoket, address):
    print("clienete conectado desde:", address)
    clientes.append(client_socket)
    
    while True:
        try:
            mensaje = client_scoket.recv(1024)
            
            if not mensaje:
                print("Cliente desconectado", address)
                clientes.remove(client_scoket)
                client_scoket.close()
                break
            print("Mensaje recibido:",mensaje.decode())
            
        except:
            clientes.remove(client_scoket)
            client_scoket.close()
            break
        
#Aceptar multples clientes
while True:
    client_socket, address = server_socket.accept()
    
    hilo = threading.Thread(target=manejar_cliente, args=(client_socket, address))
    
    hilo.start()
    
#aceptar conexion 
while True:
    client_socket, address = server_socket.accept()
    print("Cliente conectado desde:", address)

print("cliente conectado desde:", address)

#recibir datos
while True:
    mensaje = client_socket.recv(1024)

    if not mensaje:
        print("Cliente desconectado")
        break

    print("Mensaje recibido:", mensaje.decode())