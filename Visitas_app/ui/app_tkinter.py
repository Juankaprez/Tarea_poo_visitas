import tkinter as tk
from tkinter import ttk, messagebox
from modelos.visitante import Visitante

class App:
    def __init__(self, servicio):
        self.servicio = servicio

        self.root = tk.Tk()
        self.root.title("Registro de Visitantes - Tienda de Videojuegos")
        self.root.geometry("700x450")

        # ===== TITULO =====
        tk.Label(
            self.root, 
            text="Sistema de Registro de Visitantes", 
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        # ===== FORMULARIO =====
        frame_form = tk.Frame(self.root)
        frame_form.pack(pady=10)

        tk.Label(frame_form, text="Cédula").grid(row=0, column=0, padx=5, pady=5)
        self.entry_cedula = tk.Entry(frame_form)
        self.entry_cedula.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Nombre").grid(row=1, column=0, padx=5, pady=5)
        self.entry_nombre = tk.Entry(frame_form)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Motivo").grid(row=2, column=0, padx=5, pady=5)
        self.entry_motivo = tk.Entry(frame_form)
        self.entry_motivo.grid(row=2, column=1, padx=5, pady=5)

        # ===== BOTONES (IZQUIERDA + COLORES) =====
        frame_btn = tk.Frame(self.root)
        frame_btn.pack(anchor="w", padx=20, pady=10)

        btn_registrar = tk.Button(
            frame_btn,
            text="Registrar",
            command=self.registrar,
            bg="#4CAF50",
            fg="white",
            width=12
        )
        btn_registrar.grid(row=0, column=0, padx=5)

        btn_eliminar = tk.Button(
            frame_btn,
            text="Eliminar",
            command=self.eliminar,
            bg="#f44336",
            fg="white",
            width=12
        )
        btn_eliminar.grid(row=0, column=1, padx=5)

        btn_limpiar = tk.Button(
            frame_btn,
            text="Limpiar",
            command=self.limpiar,
            bg="#2196F3",
            fg="white",
            width=12
        )
        btn_limpiar.grid(row=0, column=2, padx=5)

        # ===== TABLA =====
        self.tree = ttk.Treeview(
            self.root,
            columns=("cedula", "nombre", "motivo"),
            show="headings"
        )

        self.tree.heading("cedula", text="Cédula")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("motivo", text="Motivo")

        self.tree.pack(fill=tk.BOTH, expand=True)

    def registrar(self):
        cedula = self.entry_cedula.get()
        nombre = self.entry_nombre.get()
        motivo = self.entry_motivo.get()

        if not cedula or not nombre or not motivo:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        try:
            visitante = Visitante(cedula, nombre, motivo)
            self.servicio.agregar_visitante(visitante)
            self.actualizar_tabla()
            self.limpiar()
            messagebox.showinfo("Éxito", "Visitante registrado")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def eliminar(self):
        seleccionado = self.tree.selection()

        if not seleccionado:
            messagebox.showwarning("Advertencia", "Seleccione un registro")
            return

        confirmar = messagebox.askyesno("Confirmar", "¿Desea eliminar este visitante?")
        if not confirmar:
            return

        item_id = seleccionado[0]
        item = self.tree.item(item_id)

        cedula = str(item["values"][0])

        self.servicio.eliminar_visitante(cedula)
        self.actualizar_tabla()

    def limpiar(self):
        self.entry_cedula.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_motivo.delete(0, tk.END)

    def actualizar_tabla(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        for v in self.servicio.obtener_visitantes():
            self.tree.insert("", tk.END, values=(v.cedula, v.nombre, v.motivo))

    def run(self):
        self.root.mainloop()