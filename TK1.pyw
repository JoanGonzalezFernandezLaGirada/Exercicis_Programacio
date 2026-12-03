from tkinter import *

ventana = Tk() # Tk() Es la ventana principal
ventana.config(bg="light blue") # define el color negro de fondo
ventana.geometry("1000x500") # Cambia el tamaño de la ventana
ventana.resizable(1,1)
ventana.iconbitmap('icono.ico')
ventana.title('Google Chrome')

pantalla1 = Frame()
pantalla1.config(width=500, height=150) # Definimos anchura y altura
pantalla1.config(bg="grey") # Definimos el color de fondo
pantalla1.place(x=250, y=5) 

pantalla1.config(cursor="hand2")
pantalla1.config(bd=20) # Definimos un marco de 20 pixels
pantalla1.config(relief="sunken") # Definimos que el marco esté hundido

pantalla2 = Frame()
pantalla2.config(width=500, height=150) # Definimos anchura y altura
pantalla2.config(bg="light green") # Definimos el color de fondo
pantalla2.place(x=250, y=155) 

pantalla2.config(cursor="hand2")
pantalla2.config(bd=20) # Definimos un marco de 20 pixels
pantalla2.config(relief="sunken") # Definimos que el marco esté hundido

pantalla3 = Frame()
pantalla3.config(width=500, height=150) # Definimos anchura y altura
pantalla3.config(bg="brown") # Definimos el color de fondo
pantalla3.place(x=250, y=300) 

pantalla3.config(cursor="hand2")
pantalla3.config(bd=20) # Definimos un marco de 20 pixels
pantalla3.config(relief="sunken") # Definimos que el marco esté hundido



Label(pantalla1, text="Buenas soy Google :)").place(x=160, y=10)
Label(pantalla2, text="¿Necesitas ayuda en algo?").place(x=160, y=10)
Label(pantalla3, text="Me pensaré si ayudarte").place(x=160, y=10)


imagen1=PhotoImage(file='Google.png') # Definimos la imagen
Label(pantalla1,image=imagen1).place(x=30,y=10) # La incluimos 

imagen2=PhotoImage(file='Interrogante.png') # Definimos la imagen
Label(pantalla2,image=imagen2).place(x=30,y=10) # La incluimos 



ventana.mainloop()