#para la comunicacion con el servidor
import socket
import threading
#para crear la interfaz grafica
import tkinter as tk
from tkinter import scrolledtext

client_socket = None
nombre = ""

#funcion para conectar a la red
def conectar():
    global client_socket
    global nombre
    
    nombre = entrada_nombre.get()
    host = entrada_ip.get()
    
    if nombre == "":
        return
    
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client_socket.connect((host, 5000))
    except:
        return
    
    client_socket.send(nombre.encode())
    
    frame_login.pack_forget()
    frame_chat.pack(fill= "both", expand=True)
    
    hilo = threading.Thread(target=recibir_mensajes)
    hilo.start() 
    
#funcion para recibir mensajes
def recibir_mensajes():
    
    while True:
        try:
            mensaje = client_socket.recv(1024).decode()
            if mensaje.startswith("USERS:"):
                usuarios = mensaje.replace("USERS:", "").split(",")
                lista_usuarios.delete(0, tk.END)
                for u in usuarios:
                    lista_usuarios.insert(tk.END, u)
                else:
                    area_chat.insert(tk.END, mensaje + "\n")
                    area_chat.yview(tk.END)
        except:
             break
         
#funcion para enviar mensaje
def enviar_mensaje(event=None):

    mensaje = entrada_mensaje.get()

    if mensaje == "":
        return

    client_socket.send(mensaje.encode())
    entrada_mensaje.delete(0, tk.END)
    

#crear ventana principal
ventana = tk.Tk()
ventana.title("Chat Grupal")
ventana.geometry("600x400")

#Para iniciar sesion
frame_login = tk.Frame(ventana)
frame_login.pack(expand=True)

label_nombre = tk.Label(frame_login, text="Nombre")
label_nombre.pack()

entrada_nombre = tk.Entry(frame_login)
entrada_nombre.pack()

label_ip = tk.Label(frame_login, text="IP del servidor")
label_ip.pack()

entrada_ip = tk.Entry(frame_login)
entrada_ip.insert(0,"127.0.0.1")
entrada_ip.pack()

boton_conectar = tk.Button(frame_login, text="Conectar", command=conectar)
boton_conectar.pack(pady=10)

#creacion del chat
frame_chat = tk.Frame(ventana)

area_chat = scrolledtext.ScrolledText(frame_chat)
area_chat.pack(side="left", fill="both", expand=True)

lista_usuarios = tk.Listbox(frame_chat, width=20)
lista_usuarios.pack(side="right", fill="y")

frame_mensaje = tk.Frame(ventana)

entrada_mensaje = tk.Entry(frame_mensaje)
entrada_mensaje.pack(side="left", fill="x", expand=True)
entrada_mensaje.bind("<Return>", enviar_mensaje)

boton_enviar = tk.Button(frame_mensaje, text="Enviar", command=enviar_mensaje)
boton_enviar.pack(side="right")

frame_mensaje.pack(fill="x")

#iniciar ventana
ventana.mainloop()

