import webview
import os
import subprocess
import time

# Ruta a tu HTML
file_path = 'file://' + os.path.abspath('index.html')

# Crear la ventana (con transparencia habilitada)
window = webview.create_window(
    'FondoTormenta', 
    file_path, 
    width=1920, 
    height=1080, 
    frameless=True,
    transparent=True, # Habilita que el fondo de la ventana sea transparente
    easy_drag=False
)

def set_background():
    # Esperamos un momento para que la ventana se registre en el sistema
    time.sleep(1)
    
    # Intentamos enviarla a la capa más baja (debajo de iconos)
    # 1. Declarar tipo escritorio
    subprocess.run(["xprop", "-name", "FondoTormenta", "-f", "_NET_WM_WINDOW_TYPE", "32a", "-set", "_NET_WM_WINDOW_TYPE", "_NET_WM_WINDOW_TYPE_DESKTOP"])
    
    # 2. Forzar que esté siempre debajo (Below)
    subprocess.run(["xprop", "-name", "FondoTormenta", "-f", "_NET_WM_STATE", "32a", "-set", "_NET_WM_STATE", "_NET_WM_STATE_BELOW"])
    
    # 3. Quitar de la barra de tareas y Alt+Tab
    subprocess.run(["xprop", "-name", "FondoTormenta", "-f", "_NET_WM_STATE", "32a", "-add", "_NET_WM_STATE", "_NET_WM_STATE_SKIP_TASKBAR"])
    subprocess.run(["xprop", "-name", "FondoTormenta", "-f", "_NET_WM_STATE", "32a", "-add", "_NET_WM_STATE", "_NET_WM_STATE_SKIP_PAGER"])

if __name__ == '__main__':
    # Usamos GTK que soporta mejor la transparencia en Linux
    webview.start(set_background, gui='gtk')