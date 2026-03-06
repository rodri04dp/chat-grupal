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
clientes = {}
#Guardar el historial
historial = []


#enviar mensaje a todos al mismo tiempo
def broadcast(mensaje, cliente_emisor):
    for cliente in list(clientes.keys()):
        if cliente != cliente_emisor:
           try:
              cliente.send(mensaje)
           except:
             cliente.close()
             del clientes[cliente]
            
#funcion para manejar cada cliente
def manejar_cliente(client_socket, address):
    print("cliente conectado desde:", address)
    
    nombre = client_socket.recv(1024).decode()
    clientes[client_socket] = nombre
    
    #enviar el historial al nuevo usuario
    for msg in historial:
        client_socket.send(msg)
    
    mensaje_bienvenida = f"[{nombre}] se ha unido al chat".encode()
    broadcast(mensaje_bienvenida, client_socket)
    
    while True:
        try:
            mensaje = client_socket.recv(1024)
            
            if not mensaje:
                break
            
            nombre = clientes[client_socket]
            mensaje_formateado = f"[{nombre}]: {mensaje.decode()}".encode()
            #guardar cada mensaje del historial
            historial.append(mensaje_formateado)
            
            #muestra los ultimos 50 mensajes del historial cuando un nuevo usuario se une
            if len(historial) > 50:
                historial.pop(0)
            
            print(mensaje_formateado.decode())
            broadcast(mensaje_formateado, client_socket)
            
        except:
            break
    if client_socket in clientes:
       nombre = clientes [client_socket]
       mensaje_salida = f"[{nombre}] ha salido del chat".encode()
       broadcast(mensaje_salida, client_socket)
            
       del clientes[client_socket]
            
       client_socket.close()
       print("Cliente desconectado:", address)
        
#Aceptar multples clientes
while True:
    client_socket, address = server_socket.accept()
    
    hilo = threading.Thread(target=manejar_cliente, args=(client_socket, address))
    
    hilo.start()
    
