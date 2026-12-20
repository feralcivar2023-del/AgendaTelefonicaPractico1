import os
import tkinter as tk
from tkinter import ttk, messagebox

class Contacto:
    def __init__(self, nombres: str, telefono: str, correo: str, categoria_cod: str, edad: int, favorito: bool, saldo_promedio: float):
        self.__nombres = nombres
        self.__telefono = telefono
        self.__correo = correo
        self.__categoria_cod = categoria_cod
        self.__edad = edad
        self.__favorito = favorito
        self.__saldo_promedio = saldo_promedio

    def get_nombres(self) -> str:
        return self.__nombres

    def get_telefono(self) -> str:
        return self.__telefono

    def get_correo(self) -> str:
        return self.__correo

    def get_categoria_cod(self) -> str:
        return self.__categoria_cod

    def get_categoria_nombre(self) -> str:
        if self.__categoria_cod == 'F':
            return "Familia"
        elif self.__categoria_cod == 'T':
            return "Trabajo"
        return "Otro"

    def get_edad(self) -> int:
        return self.__edad

    def is_favorito(self) -> bool:
        return self.__favorito

    def get_saldo_promedio(self) -> float:
        return self.__saldo_promedio

    def a_linea_archivo(self) -> str:
        fav_int = 1 if self.__favorito else 0
        return f"{self.__nombres}|{self.__telefono}|{self.__correo}|{self.__categoria_cod}|{self.__edad}|{fav_int}|{self.__saldo_promedio}\n"

class AgendaTelefonica:
    def __init__(self, capacidad_maxima: int = 50, archivo_datos: str = "contactos.txt"):
        self.__capacidad = capacidad_maxima
        self.__vector_contactos = [None] * capacidad_maxima
        self.__total_registrados = 0
        self.__matriz_resumen = [[0, 0], [0, 0], [0, 0]]
        self.__archivo_datos = os.path.join(os.path.dirname(os.path.abspath(__file__)), archivo_datos)
        self.__cargar_desde_archivo()

    def registrar_contacto(self, contacto: Contacto) -> bool:
        if self.__total_registrados >= self.__capacidad:
            return False
        self.__vector_contactos[self.__total_registrados] = contacto
        self.__total_registrados += 1
        self.__actualizar_matriz()
        self.__guardar_en_archivo()
        return True

    def __guardar_en_archivo(self):
        with open(self.__archivo_datos, "w", encoding="utf-8") as archivo:
            for i in range(self.__total_registrados):
                archivo.write(self.__vector_contactos[i].a_linea_archivo())

    def __cargar_desde_archivo(self):
        if not os.path.exists(self.__archivo_datos):
            return
        with open(self.__archivo_datos, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                partes = linea.strip().split("|")
                if len(partes) == 7 and self.__total_registrados < self.__capacidad:
                    c = Contacto(partes[0], partes[1], partes[2], partes[3], int(partes[4]), (partes[5] == "1"), float(partes[6]))
                    self.__vector_contactos[self.__total_registrados] = c
                    self.__total_registrados += 1
        self.__actualizar_matriz()

    def obtener_todos(self):
        lista = []
        for i in range(self.__total_registrados):
            lista.append(self.__vector_contactos[i])
        return lista

    def consultar_por_criterio(self, criterio: str):
        resultados = []
        for i in range(self.__total_registrados):
            c = self.__vector_contactos[i]
            if (criterio.lower() in c.get_nombres().lower() or
                criterio.lower() == c.get_categoria_nombre().lower()):
                resultados.append(c)
        return resultados

    def __actualizar_matriz(self):
        self.__matriz_resumen = [[0, 0], [0, 0], [0, 0]]
        for i in range(self.__total_registrados):
            c = self.__vector_contactos[i]
            fila = 0 if c.get_categoria_cod() == 'F' else (1 if c.get_categoria_cod() == 'T' else 2)
            columna = 0 if c.is_favorito() else 1
            self.__matriz_resumen[fila][columna] += 1

    def obtener_matriz(self):
        return self.__matriz_resumen
class InterfazAgendaApp:
    def __init__(self, root):
        self.agenda = AgendaTelefonica(capacidad_maxima=50)
        self.root = root
        self.root.title("✿ Sistema de Agenda Telefónica - UEA ✿")
        self.root.geometry("920x620")
        self.root.configure(bg="#FFF0F5")
        self.bg_principal = "#FFF0F5"
        self.bg_tarjeta = "#FFE4EE"
        self.rosa_boton = "#FF69B4"
        self.rosa_oscuro = "#C71585"
        self.texto_oscuro = "#4A154B"
        self.crear_widgets()
        self.llenar_tabla(self.agenda.obtener_todos())

    def crear_widgets(self):
        titulo = tk.Label(self.root, text="✿ SISTEMA DE AGENDA TELEFÓNICA (UEA) ✿", font=("Segoe UI", 16, "bold"), bg="#FFB6C1", fg=self.texto_oscuro, pady=10)
        titulo.pack(fill="x")

        frame_form = tk.LabelFrame(self.root, text=" Registrar Nuevo Contacto ", font=("Segoe UI", 10, "bold"), bg=self.bg_tarjeta, fg=self.rosa_oscuro, padx=15, pady=10)
        frame_form.pack(fill="x", padx=15, pady=10)

        tk.Label(frame_form, text="Nombres:", bg=self.bg_tarjeta, fg=self.texto_oscuro, font=("Segoe UI", 9, "bold")).grid(row=0, column=0, sticky="w", padx=5, pady=4)
        self.entry_nombres = tk.Entry(frame_form, width=25)
        self.entry_nombres.grid(row=0, column=1, padx=5, pady=4)

        tk.Label(frame_form, text="Teléfono:", bg=self.bg_tarjeta, fg=self.texto_oscuro, font=("Segoe UI", 9, "bold")).grid(row=0, column=2, sticky="w", padx=5, pady=4)
        self.entry_telefono = tk.Entry(frame_form, width=18)
        self.entry_telefono.grid(row=0, column=3, padx=5, pady=4)

        tk.Label(frame_form, text="Correo:", bg=self.bg_tarjeta, fg=self.texto_oscuro, font=("Segoe UI", 9, "bold")).grid(row=0, column=4, sticky="w", padx=5, pady=4)
        self.entry_correo = tk.Entry(frame_form, width=25)
        self.entry_correo.grid(row=0, column=5, padx=5, pady=4)

        tk.Label(frame_form, text="Categoría:", bg=self.bg_tarjeta, fg=self.texto_oscuro, font=("Segoe UI", 9, "bold")).grid(row=1, column=0, sticky="w", padx=5, pady=4)
        self.combo_categoria = ttk.Combobox(frame_form, values=["F - Familia", "T - Trabajo", "O - Otro"], state="readonly", width=22)
        self.combo_categoria.current(0)
        self.combo_categoria.grid(row=1, column=1, padx=5, pady=4)

        tk.Label(frame_form, text="Edad:", bg=self.bg_tarjeta, fg=self.texto_oscuro, font=("Segoe UI", 9, "bold")).grid(row=1, column=2, sticky="w", padx=5, pady=4)
        self.entry_edad = tk.Entry(frame_form, width=18)
        self.entry_edad.grid(row=1, column=3, padx=5, pady=4)

        tk.Label(frame_form, text="Saldo ($):", bg=self.bg_tarjeta, fg=self.texto_oscuro, font=("Segoe UI", 9, "bold")).grid(row=1, column=4, sticky="w", padx=5, pady=4)
        self.entry_saldo = tk.Entry(frame_form, width=12)
        self.entry_saldo.grid(row=1, column=5, sticky="w", padx=5, pady=4)

        self.var_favorito = tk.BooleanVar()
        chk_fav = tk.Checkbutton(frame_form, text="★ Contacto Favorito", variable=self.var_favorito, bg=self.bg_tarjeta, fg=self.rosa_oscuro, selectcolor="#FFF0F5", font=("Segoe UI", 9, "bold"))
        chk_fav.grid(row=1, column=5, sticky="e", padx=5, pady=4)

        frame_botones = tk.Frame(self.root, bg=self.bg_principal)
        frame_botones.pack(fill="x", padx=15, pady=5)

        tk.Button(frame_botones, text="✚ Registrar Contacto", command=self.accion_registrar, bg=self.rosa_boton, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=6).pack(side="left", padx=5)
        tk.Button(frame_botones, text="📋 Visualizar Todos", command=self.accion_visualizar, bg="#FF85C1", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=6).pack(side="left", padx=5)

        self.entry_buscar = tk.Entry(frame_botones, width=20)
        self.entry_buscar.pack(side="left", padx=(15, 4))
        tk.Button(frame_botones, text="🔍 Consultar", command=self.accion_consultar, bg="#DB7093", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=10, pady=6).pack(side="left", padx=2)
        tk.Button(frame_botones, text="📊 Reporte Matriz 3x2", command=self.accion_reporte, bg=self.rosa_oscuro, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=6).pack(side="left", padx=8)
        tk.Button(frame_botones, text="✖ Salir", command=self.root.quit, bg="#8B2252", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=6).pack(side="right", padx=5)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#FFF8FA", foreground=self.texto_oscuro, rowheight=26, fieldbackground="#FFF8FA")
        style.configure("Treeview.Heading", background="#FFB6C1", foreground=self.texto_oscuro, font=("Segoe UI", 9, "bold"))

        columnas = ("nombres", "telefono", "correo", "categoria", "edad", "favorito", "saldo")
        self.tabla = ttk.Treeview(self.root, columns=columnas, show="headings", height=12)
        for col, txt, w in [("nombres", "Nombres Completos", 180), ("telefono", "Teléfono", 105), ("correo", "Correo Electrónico", 190), ("categoria", "Categoría", 105), ("edad", "Edad", 65), ("favorito", "Favorito", 75), ("saldo", "Saldo ($)", 85)]:
            self.tabla.heading(col, text=txt)
            self.tabla.column(col, width=w, anchor="center")
        self.tabla.pack(fill="both", expand=True, padx=15, pady=10)
    def accion_registrar(self):
        try:
            nombres = self.entry_nombres.get().strip()
            if not nombres:
                raise ValueError("El campo Nombres no puede estar vacío.")
            if "|" in nombres:
                raise ValueError("El nombre no puede contener el símbolo '|'.")
            telefono = self.entry_telefono.get().strip()
            if not telefono.isdigit() or len(telefono) < 7:
                raise ValueError("El teléfono debe contener solo números (mínimo 7 dígitos).")
            correo = self.entry_correo.get().strip()
            if "@" not in correo or "|" in correo:
                raise ValueError("Ingrese un correo electrónico válido.")
            cat_cod = self.combo_categoria.get()[0]
            edad = int(self.entry_edad.get().strip())
            if edad <= 0 or edad > 120:
                raise ValueError("La edad debe estar entre 1 y 120 años.")
            saldo = float(self.entry_saldo.get().strip())
            if saldo < 0:
                raise ValueError("El saldo no puede ser negativo.")
            favorito = self.var_favorito.get()

            nuevo = Contacto(nombres, telefono, correo, cat_cod, edad, favorito, saldo)
            if self.agenda.registrar_contacto(nuevo):
                messagebox.showinfo("Registro Exitoso", f"Contacto '{nombres}' registrado y guardado en contactos.txt.")
                for e in (self.entry_nombres, self.entry_telefono, self.entry_correo, self.entry_edad, self.entry_saldo):
                    e.delete(0, tk.END)
                self.var_favorito.set(False)
                self.accion_visualizar()
            else:
                messagebox.showerror("Agenda Llena", "Capacidad máxima alcanzada.")
        except ValueError as e:
            messagebox.showerror("Error de Validación", str(e))

    def llenar_tabla(self, lista_contactos):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        for c in lista_contactos:
            fav_txt = "★ Sí" if c.is_favorito() else "No"
            self.tabla.insert("", tk.END, values=(c.get_nombres(), c.get_telefono(), c.get_correo(), f"{c.get_categoria_nombre()} ({c.get_categoria_cod()})", f"{str(c.get_edad())} años", fav_txt, f"${c.get_saldo_promedio():.2f}"))

    def accion_visualizar(self):
        todos = self.agenda.obtener_todos()
        self.llenar_tabla(todos)
        if not todos:
            messagebox.showinfo("Agenda Vacía", "Aún no hay contactos registrados.")

    def accion_consultar(self):
        criterio = self.entry_buscar.get().strip()
        if not criterio:
            messagebox.showwarning("Consulta", "Escriba un nombre o categoría para buscar.")
            return
        encontrados = self.agenda.consultar_por_criterio(criterio)
        self.llenar_tabla(encontrados)
        if not encontrados:
            messagebox.showinfo("Sin Resultados", f"No se encontraron contactos con '{criterio}'.")

    def accion_reporte(self):
        matriz = self.agenda.obtener_matriz()
        categorias = ["Familia", "Trabajo", "Otro"]
        ventana_rep = tk.Toplevel(self.root)
        ventana_rep.title("✿ Reporte de Resumen - Matriz 3x2 ✿")
        ventana_rep.geometry("420x230")
        ventana_rep.configure(bg="#FFF0F5")
        tk.Label(ventana_rep, text="REPORTE DE CONTACTOS (MATRIZ 3x2)", font=("Segoe UI", 11, "bold"), bg="#FFB6C1", fg=self.texto_oscuro, pady=8).pack(fill="x")
        tabla_rep = ttk.Treeview(ventana_rep, columns=("cat", "si", "no", "tot"), show="headings", height=4)
        for col, txt in [("cat", "Categoría"), ("si", "Favorito: Sí"), ("no", "Favorito: No"), ("tot", "Total")]:
            tabla_rep.heading(col, text=txt)
            tabla_rep.column(col, width=95, anchor="center")
        for i in range(3):
            si, no = matriz[i][0], matriz[i][1]
            tabla_rep.insert("", tk.END, values=(categorias[i], si, no, si + no))
        tabla_rep.pack(padx=15, pady=15)

if __name__ == "__main__":
    ventana = tk.Tk()
    app = InterfazAgendaApp(ventana)
    ventana.mainloop()
