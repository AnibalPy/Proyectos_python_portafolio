
import tkinter as tk
from tkinter import messagebox

def cambiar_texto():
    mensaje = entrada.get()
    etiqueta.config(text=mensaje)
    messagebox.showinfo("Información", "El texto ha sido cambiado.")   
    messagebox.showwarning("Advertencia", "Este es un mensaje de advertencia.")
    messagebox.showerror("Error", "Este es un mensaje de error.")
    messagebox.askquestion("Pregunta", "¿Deseas continuar?")
    messagebox.askokcancel("Confirmar", "¿Estás seguro de que deseas continuar?")
    

ventana = tk.Tk()

ventana.title("Ejemplo de Tkinter")
ventana.geometry("300x200") 
etiqueta = tk.Label(ventana, text="Hola, Mundo!")
etiqueta.pack(pady=10)

boton = tk.Button(ventana, text="Cambiar Texto", command=cambiar_texto)
boton.pack(pady=10)
entrada = tk.Entry(ventana)
entrada.pack(pady=10)

ventana.mainloop()