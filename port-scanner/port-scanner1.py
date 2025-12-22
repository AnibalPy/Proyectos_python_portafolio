# Scanner de Puertos en Python
import tkinter as tk
from tkinter import messagebox
import socket

def cambiar_texto():
    mensaje = entrada.get()
    etiqueta.config(text=mensaje)
   # messagebox.showinfo("Información", "El texto ha sido cambiado.")   
   # messagebox.showwarning("Advertencia", "Este es un mensaje de advertencia.")
   # messagebox.showerror("Error", "Este es un mensaje de error.")
   # messagebox.askquestion("Pregunta", "¿Deseas continuar?")
    messagebox.askokcancel("Confirmar", "¿Estás seguro de que deseas continuar?")
    

ventana = tk.Tk()

ventana.title("Ejemplo de Tkinter")
ventana.geometry("600x200") 
etiqueta = tk.Label(ventana, text="Hola, Mundo!")
etiqueta.pack(pady=10)

boton = tk.Button(ventana, text="Ingresa la dirección IP o el nombre del host a escanear: ", command=cambiar_texto)
boton.pack(pady=10)
entrada = tk.Entry(ventana)
entrada.pack(pady=10)

ventana.mainloop()



#ip = input("Ingresa la dirección IP o el nombre del host a escanear: ")


for puerto in range(1, 65535):


    # Crear un socket ipv4 y tipo de socket TCP
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)  # Establece un tiempo de espera de 5 segundos
    resultado = sock.connect_ex((ip, puerto))  # Conecta al puerto  

    if resultado == 0:
        print(f"Puerto {puerto}: Abierto")
        sock.close()
    else:
        print(f"Puerto {puerto}: Cerrado")