from tkinter import *

ventana = Tk()
ventana.title('Prueba de campos de texto')
ventana.config(bg="yellow")
ventana.geometry("1000x500")
ventana.resizable(1, 1)


pantalla1 = Frame(ventana, width=500, height=200, bg='lightblue')
pantalla1.pack(pady=10)
pregunta1 = Label(pantalla1, text='¿Cuántos años tienes?: ', bg='lightblue', fg="darkblue", font=("Arial", 11, "bold"))
pregunta1.grid(row=0, column=0, padx=20, pady=20)
cuadroTexto1 = Entry(pantalla1, justify=LEFT)
cuadroTexto1.grid(row=0, column=1, padx=20, pady=20)


pantalla2 = Frame(ventana, width=500, height=200, bg='lightgreen')
pantalla2.pack(pady=10)
pregunta2 = Label(pantalla2, text='¿De qué género eres?: ', bg='lightgreen', fg="darkgreen",font=("Batang", 13, "bold"))
pregunta2.grid(row=0, column=0, padx=20, pady=20)
cuadroTexto2 = Entry(pantalla2, justify=CENTER)  
cuadroTexto2.grid(row=0, column=1, padx=20, pady=20)


pantalla3 = Frame(ventana, width=500, height=200, bg='lightcoral')
pantalla3.pack(pady=10)
pregunta3 = Label(pantalla3, text='¿Cuantos pollos comes al dia?: ', bg='lightcoral', fg="darkred",font=("Agency", 15, "bold"))
pregunta3.grid(row=0, column=0, padx=20, pady=20)
cuadroTexto3 = Entry(pantalla3, justify=RIGHT)  
cuadroTexto3.grid(row=0, column=1, padx=20, pady=20)


pantalla4 = Frame(ventana, width=500, height=200, bg='plum')
pantalla4.pack(pady=10)
pregunta4 = Label(pantalla4, text='¿Te dedicarías al Parchís?: ', bg='plum', fg="purple",font=("Aharoni", 9, "bold"))
pregunta4.grid(row=0, column=0, padx=20, pady=20)
cuadroTexto4 = Entry(pantalla4, show="*", justify=LEFT)  
cuadroTexto4.grid(row=0, column=1, padx=20, pady=20)



ventana.mainloop()