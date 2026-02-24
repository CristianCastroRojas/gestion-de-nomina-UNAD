# ============================
# IMPORTACIONES
# ============================
import tkinter as tk
from tkinter import messagebox
from interfaz_registro import RegistroApp


# ============================
# CLASE E INTERFAZ DE LOGIN
# ============================
class LoginApp:

    # ===================================
    # CONSTANTES DEFINIDA COMO CONTRASEÑA
    # ===================================
    CONTRASENA_CORRECTA = "4682"

    # ================================================
    # CONSTANTES DEFINIDAS COMO VARIABLES PARA EL TEMA
    # ================================================
    COLOR_FONDO = "#f0f2f5"
    COLOR_PRIMARIO = "#1a73e8"
    COLOR_TEXTO = "#202124"
    COLOR_BLANCO = "#ffffff"

    # ===================================
    # DEFINICION DE METODOS
    # ===================================
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Gestión de Nomina - Constructora Mejor")
        self.ventana.geometry("450x400")
        self.ventana.configure(bg=self.COLOR_FONDO)
        self.ventana.resizable(False, False)

        # Centrar ventana
        self.centrar_ventana()
        self.crear_widgets()

    # ===================================
    # METODOS PARA CENTRAR LA VENTANA
    # ===================================
    def centrar_ventana(self):
        self.ventana.update_idletasks()
        ancho = self.ventana.winfo_width()
        alto = self.ventana.winfo_height()
        x = (self.ventana.winfo_screenwidth() // 2) - (ancho // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (alto // 2)
        self.ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

    # ===================================
    # METODOS PARA CREAR LOS WIDGETS
    # ===================================
    def crear_widgets(self):
        # ===================================
        # CONTENEDOR PRINCIPAL
        # ===================================
        main_frame = tk.Frame(
            self.ventana,
            bg=self.COLOR_BLANCO,
            bd=0,
            highlightthickness=1,
            highlightbackground="#dadce0",
        )
        main_frame.place(relx=0.5, rely=0.5, anchor="center", width=350, height=300)

        # ===================================
        # TÍTULO
        # ===================================
        lbl_titulo = tk.Label(
            main_frame,
            text="Constructora Mejor",
            font=("Segoe UI", 16, "bold"),
            bg=self.COLOR_BLANCO,
            fg=self.COLOR_PRIMARIO,
        )
        lbl_titulo.pack(pady=(30, 10))

        lbl_subtitulo = tk.Label(
            main_frame,
            text="Gestión de Nómina",
            font=("Segoe UI", 10),
            bg=self.COLOR_BLANCO,
            fg="#5f6368",
        )
        lbl_subtitulo.pack()

        # ===================================
        # CONTENEDOR PARA LA CONTRASEÑA
        # ===================================
        input_frame = tk.Frame(main_frame, bg=self.COLOR_BLANCO)
        input_frame.pack(pady=20, padx=40, fill="x")

        lbl_contrasena = tk.Label(
            input_frame,
            text="Introduzca su clave de acceso:",
            font=("Segoe UI", 9),
            bg=self.COLOR_BLANCO,
            fg=self.COLOR_TEXTO,
        )
        lbl_contrasena.pack(anchor="w", pady=(0, 5))

        self.entry_contrasena = tk.Entry(
            input_frame,
            show="*",
            font=("Segoe UI", 12),
            bg="#f1f3f4",
            bd=0,
            highlightthickness=1,
            highlightbackground="#dadce0",
        )
        self.entry_contrasena.pack(fill="x", ipady=8)
        self.entry_contrasena.focus_set()

        # ===================================
        # BIND ENTER KEY
        # ===================================
        self.entry_contrasena.bind("<Return>", lambda e: self.validar_acceso())

        # ===================================
        # BOTÓN INGRESAR
        # ===================================
        self.btn_ingresar = tk.Button(
            main_frame,
            text="INGRESAR",
            command=self.validar_acceso,
            font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_PRIMARIO,
            fg=self.COLOR_BLANCO,
            activebackground="#174ea6",
            activeforeground=self.COLOR_BLANCO,
            cursor="hand2",
            bd=0,
            padx=20,
            pady=10,
        )
        self.btn_ingresar.pack(pady=(10, 20))

        # ===================================
        # PIE DE PÁGINA
        # ===================================
        lbl_autor = tk.Label(
            self.ventana,
            text="Autor: Cristian Andres Castro Rojas",
            font=("Segoe UI", 8),
            bg=self.COLOR_FONDO,
            fg="#5f6368",
        )
        lbl_autor.pack(side="bottom", pady=10)

    # ===================================
    # METODOS PARA VALIDAR EL ACCESO
    # ===================================
    def validar_acceso(self):
        contrasena = self.entry_contrasena.get()
        if contrasena == self.CONTRASENA_CORRECTA:
            self.ventana.withdraw()
            RegistroApp()
        else:
            messagebox.showerror(
                "Acceso Denegado", "La contraseña ingresada es incorrecta."
            )
            self.entry_contrasena.delete(0, tk.END)

    # ===================================
    # METODOS PARA EJECUTAR LA APLICACIÓN
    # ===================================
    def ejecutar(self):
        self.ventana.mainloop()
