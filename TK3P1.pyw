from tkinter import *

ventana = Tk()
ventana.title("Ejercicio TK3P1")
ventana.geometry("800x650")

# Frame donde se van a mostrar los elementos que tendré :)
pantalla = Frame(ventana, width=700, height=400, bg="lightgray")
pantalla.pack(pady=10)


etiqueta1 = Label(pantalla, text="Etiqueta 1")
etiqueta2 = Label(pantalla, text="Etiqueta 2")
campo1 = Entry(pantalla)
campo2 = Entry(pantalla)
caja1 = Text(pantalla, width=30, height=2)
boton1 = Button(pantalla, text="Botón 1")
boton2 = Button(pantalla, text="Botón 2")


# Funciones para que se muestren :)
def mostrarEtiqueta1():
    etiqueta1.pack(pady=2)

def mostrarEtiqueta2():
    etiqueta2.pack(pady=2)

def mostrarCampo1():
    campo1.pack(pady=2)

def mostrarCampo2():
    campo2.pack(pady=2)

def mostrarCaja1():
    caja1.pack(pady=2)

def mostrarBoton1():
    boton1.pack(pady=2)

def mostrarBoton2():
    boton2.pack(pady=2)

# Funciones para cambiar las características de todos :D
def ponerFondoAzul():
    etiqueta1.config(bg="lightblue")
    etiqueta2.config(bg="lightblue")
    campo1.config(bg="lightblue")
    campo2.config(bg="lightblue")
    caja1.config(bg="lightblue")
    boton1.config(bg="lightblue")
    boton2.config(bg="lightblue")

def ponerLetraRoja():
    etiqueta1.config(fg="red")
    etiqueta2.config(fg="red")
    campo1.config(fg="red")
    campo2.config(fg="red")
    caja1.config(fg="red")
    boton1.config(fg="red")
    boton2.config(fg="red")

def ponerLetraGrande():
    etiqueta1.config(font=("Arial", 14))
    etiqueta2.config(font=("Arial", 14))
    campo1.config(font=("Arial", 14))
    campo2.config(font=("Arial", 14))
    caja1.config(font=("Arial", 14))
    boton1.config(font=("Arial", 14))
    boton2.config(font=("Arial", 14))

# Aquí creo los botones para crear ._.
Button(ventana, text="Crear Etiqueta 1", command=mostrarEtiqueta1).pack()
Button(ventana, text="Crear Etiqueta 2", command=mostrarEtiqueta2).pack()
Button(ventana, text="Crear Campo 1", command=mostrarCampo1).pack()
Button(ventana, text="Crear Campo 2", command=mostrarCampo2).pack()
Button(ventana, text="Crear Caja 1", command=mostrarCaja1).pack()
Button(ventana, text="Crear Botón 1", command=mostrarBoton1).pack()
Button(ventana, text="Crear Botón 2", command=mostrarBoton2).pack()

# Creo los botones que cambiarán las características .-.
Button(ventana, text="Fondo Azul a todos", command=ponerFondoAzul).pack(pady=2)
Button(ventana, text="Letra Roja a todos", command=ponerLetraRoja).pack(pady=2)
Button(ventana, text="Letra Grande a todos", command=ponerLetraGrande).pack(pady=2)

ventana.mainloop()

