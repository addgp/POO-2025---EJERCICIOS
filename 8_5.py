import tkinter as tk
from tkinter import messagebox, Toplevel


class Huesped:
    def __init__(self, n, a, d, f):
        self.nombre = n
        self.apellidos = a
        self.documento = d
        self.fecha_ingreso = f


class Habitacion:
    def __init__(self, num, p):
        self.numero = num
        self.precio = p
        self.disponible = True
        self.huesped = None

    def ocupar(self, h):
        self.disponible = False
        self.huesped = h

    def liberar(self):
        self.disponible = True
        self.huesped = None


class HotelGUI:
    def __init__(self, root):
        self.root = root
        self.habs = []

        for i in range(1, 11):
            precio = 120000 if i <= 5 else 160000
            self.habs.append(Habitacion(i, precio))

        barra = tk.Menu(self.root)
        menu = tk.Menu(barra, tearoff=0)
        menu.add_command(label="Consultar habitaciones", command=self.ventana_consultar)
        menu.add_command(label="Salida de huésped", command=self.ventana_salida)
        barra.add_cascade(label="Opciones", menu=menu)
        root.config(menu=barra)

    def buscar(self, n):
        for h in self.habs:
            if h.numero == n:
                return h
        return None

    def ventana_listado(self, master):
        f = tk.Frame(master)
        f.pack(pady=10)

        for h in self.habs:
            est = "Disponible" if h.disponible else "No disponible"
            tk.Label(f, text=f"Habitación {h.numero}: {est}").pack(anchor="w")

    def ventana_consultar(self):
        v = Toplevel(self.root)
        v.title("Consultar habitaciones")
        v.geometry("350x300")

        self.ventana_listado(v)

        f2 = tk.Frame(v)
        f2.pack(pady=10)
        tk.Label(f2, text="Número habitación").grid(row=0, column=0)
        entrada = tk.Entry(f2)
        entrada.grid(row=0, column=1)

        def abrir_registro():
            try:
                num = int(entrada.get())
            except:
                messagebox.showerror("Error", "Número inválido")
                return

            hab = self.buscar(num)
            if not hab or not hab.disponible:
                messagebox.showerror("Error", "Habitación no disponible")
                return

            self.form_ingreso(hab)

        tk.Button(v, text="Ingresar huésped", command=abrir_registro).pack(pady=10)

    def form_ingreso(self, hab):
        v = Toplevel(self.root)
        v.title(f"Habitación {hab.numero}")
        v.geometry("350x300")

        f = tk.Frame(v)
        f.pack(pady=10)

        tk.Label(f, text="Nombre").grid(row=0, column=0)
        e1 = tk.Entry(f)
        e1.grid(row=0, column=1)

        tk.Label(f, text="Apellidos").grid(row=1, column=0)
        e2 = tk.Entry(f)
        e2.grid(row=1, column=1)

        tk.Label(f, text="Documento").grid(row=2, column=0)
        e3 = tk.Entry(f)
        e3.grid(row=2, column=1)

        tk.Label(f, text="Fecha ingreso (dd/mm/aaaa)").grid(row=3, column=0)
        e4 = tk.Entry(f)
        e4.grid(row=3, column=1)

        def registrar():
            if not e1.get() or not e2.get() or not e3.get() or not e4.get():
                messagebox.showerror("Error", "Campos vacíos")
                return

            h = Huesped(e1.get(), e2.get(), e3.get(), e4.get())
            hab.ocupar(h)
            messagebox.showinfo("OK", "Huésped registrado")
            v.destroy()

        tk.Button(v, text="Registrar", command=registrar).pack(pady=15)

    def ventana_salida(self):
        v = Toplevel(self.root)
        v.title("Salida de huésped")
        v.geometry("350x300")

        f = tk.Frame(v)
        f.pack(pady=10)

        tk.Label(f, text="Número habitación").grid(row=0, column=0)
        entrada = tk.Entry(f)
        entrada.grid(row=0, column=1)

        def abrir_salida():
            try:
                num = int(entrada.get())
            except:
                messagebox.showerror("Error", "Número inválido")
                return

            hab = self.buscar(num)
            if not hab or hab.disponible:
                messagebox.showerror("Error", "No está ocupada")
                return

            self.form_salida(hab)

        tk.Button(v, text="Continuar", command=abrir_salida).pack(pady=10)

    def validar_fechas(self, fi, fs):
        try:
            d1, m1, a1 = map(int, fi.split("/"))
            d2, m2, a2 = map(int, fs.split("/"))
            return (a2, m2, d2) > (a1, m1, d1)
        except:
            return False

    def dias(self, fi, fs):
        from datetime import date
        d1, m1, a1 = map(int, fi.split("/"))
        d2, m2, a2 = map(int, fs.split("/"))
        return (date(a2, m2, d2) - date(a1, m1, d1)).days

    def form_salida(self, hab):
        v = Toplevel(self.root)
        v.title("Salida")
        v.geometry("350x300")

        f = tk.Frame(v)
        f.pack(pady=10)

        tk.Label(f, text=f"Habitación {hab.numero}").grid(row=0, column=0, columnspan=2)
        tk.Label(f, text=f"Huésped: {hab.huesped.nombre} {hab.huesped.apellidos}").grid(row=1, column=0, columnspan=2)

        tk.Label(f, text="Fecha salida (dd/mm/aaaa)").grid(row=2, column=0)
        e = tk.Entry(f)
        e.grid(row=2, column=1)

        def calcular():
            fs = e.get()
            if not self.validar_fechas(hab.huesped.fecha_ingreso, fs):
                messagebox.showerror("Error", "Fecha inválida")
                return

            d = self.dias(hab.huesped.fecha_ingreso, fs)
            total = d * hab.precio

            if messagebox.askyesno("Confirmar", f"Días: {d}\nTotal: ${total}\n¿Registrar salida?"):
                hab.liberar()
                v.destroy()

        tk.Button(v, text="Calcular total", command=calcular).pack(pady=15)


root = tk.Tk()
root.title("Hotel")
root.geometry("400x350")
HotelGUI(root)
root.mainloop()
