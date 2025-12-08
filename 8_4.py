import tkinter as tk
from tkinter import ttk, filedialog, messagebox


class Empleado:
    def __init__(self, nombre, apellidos, cargo, genero, salario_dia,
                 dias_trabajados, otros_ingresos, salud, pension):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.salud = salud
        self.pension = pension

    def salario_mensual(self):
        return (self.dias_trabajados * self.salario_dia) + self.otros_ingresos - self.salud - self.pension


class VentanaAgregarEmpleado(tk.Toplevel):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.title("Agregar empleado")
        self.geometry("350x450")

        tk.Label(self, text="Nombre").pack()
        self.nombre = tk.Entry(self)
        self.nombre.pack()

        tk.Label(self, text="Apellidos").pack()
        self.apellidos = tk.Entry(self)
        self.apellidos.pack()

        tk.Label(self, text="Cargo").pack()
        self.cargo = tk.Listbox(self, height=3, exportselection=False)
        for c in ["directivo", "estratégico", "operativo"]:
            self.cargo.insert(tk.END, c)
        self.cargo.pack()

        tk.Label(self, text="Género").pack()
        self.genero = tk.StringVar()
        tk.Checkbutton(self, text="Masculino", variable=self.genero, onvalue="Masculino").pack()
        tk.Checkbutton(self, text="Femenino", variable=self.genero, onvalue="Femenino").pack()

        tk.Label(self, text="Salario por día").pack()
        self.salario_dia = tk.Entry(self)
        self.salario_dia.pack()

        tk.Label(self, text="Días trabajados (1-31)").pack()
        self.dias = tk.Spinbox(self, from_=1, to=31)
        self.dias.pack()

        tk.Label(self, text="Otros ingresos").pack()
        self.otros = tk.Entry(self)
        self.otros.pack()

        tk.Label(self, text="Pagos por salud").pack()
        self.salud = tk.Entry(self)
        self.salud.pack()

        tk.Label(self, text="Aporte pensión").pack()
        self.pension = tk.Entry(self)
        self.pension.pack()

        tk.Button(self, text="Guardar empleado", command=self.guardar).pack(pady=10)

    def guardar(self):
        try:
            empleado = Empleado(
                self.nombre.get(),
                self.apellidos.get(),
                self.cargo.get(tk.ACTIVE),
                self.genero.get(),
                float(self.salario_dia.get()),
                int(self.dias.get()),
                float(self.otros.get()),
                float(self.salud.get()),
                float(self.pension.get())
            )
        except:
            messagebox.showerror("Error", "Datos inválidos")
            return

        self.app.empleados.append(empleado)
        messagebox.showinfo("OK", "Empleado agregado")
        self.destroy()


class VentanaNomina(tk.Toplevel):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.title("Nomina")
        self.geometry("600x400")

        columnas = ("nombre", "apellidos", "salario")
        tabla = ttk.Treeview(self, columns=columnas, show="headings")
        tabla.heading("nombre", text="Nombre")
        tabla.heading("apellidos", text="Apellidos")
        tabla.heading("salario", text="Salario mensual")

        tabla.pack(fill=tk.BOTH, expand=True)

        total = 0
        for emp in self.app.empleados:
            salario = emp.salario_mensual()
            total += salario
            tabla.insert("", tk.END, values=(emp.nombre, emp.apellidos, round(salario, 2)))

        tk.Label(self, text=f"Total nómina: {round(total, 2)}", font=("Arial", 12, "bold")).pack(pady=10)


class Aplicacion:
    def __init__(self):
        self.empleados = []
        self.root = tk.Tk()
        self.root.title("Gestor de Nómina")
        self.root.geometry("400x200")

        barra = tk.Menu(self.root)

        menu_empleado = tk.Menu(barra, tearoff=0)
        menu_empleado.add_command(label="Agregar empleado", command=self.abrir_agregar)
        menu_empleado.add_command(label="Calcular nómina", command=self.abrir_nomina)
        menu_empleado.add_command(label="Guardar archivo", command=self.guardar_archivo)

        barra.add_cascade(label="Opciones", menu=menu_empleado)   

        self.root.config(menu=barra)

        self.root.mainloop()

    def abrir_agregar(self):
        VentanaAgregarEmpleado(self)

    def abrir_nomina(self):
        if not self.empleados:
            messagebox.showwarning("Vacío", "No hay empleados registrados")
            return
        VentanaNomina(self)

    def guardar_archivo(self):
        if not self.empleados:
            messagebox.showwarning("Vacío", "No hay empleados para guardar")
            return

        carpeta = filedialog.askdirectory()
        if carpeta == "":
            return

        ruta = carpeta + "/Nómina.txt"

        total = 0
        with open(ruta, "w", encoding="utf-8") as f:
            for emp in self.empleados:
                salario = emp.salario_mensual()
                total += salario
                f.write(f"{emp.nombre} {emp.apellidos} - {emp.cargo} - ${round(salario,2)}\n")
            f.write(f"\nTOTAL NÓMINA: ${round(total,2)}")

        messagebox.showinfo("Listo", f"Archivo guardado en:\n{ruta}")


Aplicacion()
