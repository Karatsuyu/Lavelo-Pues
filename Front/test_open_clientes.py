import tkinter as tk
from Front.vistas.inicio import InicioApp

root = tk.Tk()
app = InicioApp(root)
print('Antes de abrir, clientes_ventana is', app.clientes_ventana)
app.abrir_gestionar_clientes()
print('Después de abrir, clientes_ventana is', app.clientes_ventana)
# Comprobar atributos si existe
if app.clientes_ventana is not None:
    print('winfo_exists:', app.clientes_ventana.winfo_exists())
    print('title:', app.clientes_ventana.title())
    # cerrar ventanas creadas para que no queden abiertos
    app.clientes_ventana.destroy()
root.destroy()
print('Test finished')
