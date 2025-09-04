import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
import os

root = tk.Tk()

menu_bar = tk.Menu(root)
root.config(menu=menu_bar)

texto_area = tk.Text(root)
texto_area.pack(expand=True, fill="both")

file_menu = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Archivo", menu=file_menu)

ruta_archivo_actual = None

def hay_cambios_sin_guardar():
    actual = texto_area.get(1.0, tk.END)
    return actual != texto_guardado.rstrip()

def nuevo_archivo():
    global ruta_archivo_actual
    if hay_cambios_sin_guardar():
        respuesta = messagebox.askyesnocancel("Cambios sin guardar", "¿Quieres guardar los cambios antes de crear un nuevo archivo?")
        if respuesta:
            guardar_archivo()
        elif respuesta is None:
            return
        
    ruta_archivo_actual = None
    texto_area.delete(1.0, tk.END)
    root.title("Editor de texto - Nuevo archivo")

texto_guardado = ""

def abrir_archivo():
    global ruta_archivo_actual, texto_guardado

    if hay_cambios_sin_guardar():
        respuesta = messagebox.askyesnocancel("Cambios sin guardar", "¿Quieres guardar los cambios antes de crear un nuevo archivo?")
        if respuesta:
            guardar_archivo()
        elif respuesta is None:
            return

    ruta = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
    )

    if ruta:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
            texto_area.delete(1.0, tk.END)
            texto_area.insert(tk.END, contenido)
            texto_guardado = contenido
            root.title(f"Editor de texto - {os.path.basename(ruta)}")

        messagebox.showinfo("Archivo abierto", "El archivo se abrió correctamente.")

def guardar_archivo():
    ruta = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
    )

    if ruta:
        contenido = texto_area.get(1.0, tk.END)
        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write(contenido)

    global texto_guardado
    texto_guardado = contenido
    root.title(f"Editor de texto - {os.path.basename(ruta)}")

    messagebox.showinfo("Archivo guardado", "El archivo se guardó correctamente.")

def salir_app():
    if hay_cambios_sin_guardar():
        respuesta = messagebox.askyesnocancel("Cambios sin guardar", "¿Quieres guardar los cambios antes de crear un nuevo archivo?")
        if respuesta:
            guardar_archivo()
        elif respuesta is None:
            return
    root.quit()

file_menu.add_command(label="Nuevo", command=nuevo_archivo, accelerator="Ctrl+N")
file_menu.add_command(label="Abrir", command=abrir_archivo, accelerator="Ctrl+O")
file_menu.add_command(label="Guardar", command=guardar_archivo, accelerator="Ctrl+S")
file_menu.add_separator()
file_menu.add_command(label="Salir", command=salir_app, accelerator="Ctrl+Q")

root.bind("<Control-n>", lambda event: nuevo_archivo())
root.bind("<Control-o>", lambda event: abrir_archivo())
root.bind("<Control-s>", lambda event: guardar_archivo())
root.bind("<Control-q>", lambda event: root.quit())



root.mainloop()
