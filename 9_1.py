import tkinter as tk
from tkinter import ttk

class Contacto:
    def __init__(self, nombres, apellidos, fecha, direccion, telefono, correo):
        self.nombres = nombres
        self.apellidos = apellidos
        self.fecha = fecha
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo

    def __str__(self):
        return f"{self.nombres} {self.apellidos} | {self.fecha} | {self.telefono}"

class VentanaAgenda:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Agenda de Contactos")
        self.ventana.geometry("500x500")

        self.nombres = tk.StringVar()
        self.apellidos = tk.StringVar()
        self.direccion = tk.StringVar()
        self.telefono = tk.StringVar()
        self.correo = tk.StringVar()

        tk.Label(self.ventana, text="Nombres").pack()
        tk.Entry(self.ventana, textvariable=self.nombres).pack()

        tk.Label(self.ventana, text="Apellidos").pack()
        tk.Entry(self.ventana, textvariable=self.apellidos).pack()

        tk.Label(self.ventana, text="Fecha de nacimiento").pack()

        f = tk.Frame(self.ventana)
        f.pack()

        self.dia = ttk.Combobox(f, values=list(range(1, 32)), width=5)
        self.dia.set(1)
        self.dia.pack(side="left")

        self.mes = ttk.Combobox(f, values=list(range(1, 13)), width=5)
        self.mes.set(1)
        self.mes.pack(side="left")

        self.anio = ttk.Combobox(f, values=list(range(1950, 2030)), width=7)
        self.anio.set(2000)
        self.anio.pack(side="left")

        tk.Label(self.ventana, text="Dirección").pack()
        tk.Entry(self.ventana, textvariable=self.direccion).pack()

        tk.Label(self.ventana, text="Teléfono").pack()
        tk.Entry(self.ventana, textvariable=self.telefono).pack()

        tk.Label(self.ventana, text="Correo").pack()
        tk.Entry(self.ventana, textvariable=self.correo).pack()

        tk.Button(self.ventana, text="Agregar", command=self.agregar).pack(pady=10)

        self.lista = tk.Listbox(self.ventana, width=60, height=10)
        self.lista.pack(pady=15)

        self.ventana.mainloop()

    def agregar(self):
        fecha = f"{self.dia.get()}/{self.mes.get()}/{self.anio.get()}"

        c = Contacto(
            self.nombres.get(),
            self.apellidos.get(),
            fecha,
            self.direccion.get(),
            self.telefono.get(),
            self.correo.get()
        )

        self.lista.insert(tk.END, str(c))

        self.nombres.set("")
        self.apellidos.set("")
        self.direccion.set("")
        self.telefono.set("")
        self.correo.set("")

VentanaAgenda()
