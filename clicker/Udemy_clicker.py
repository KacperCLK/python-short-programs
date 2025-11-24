import tkinter as tk
import keyboard
import pyautogui
from screeninfo import get_monitors

def handle_button_click(short_key = False):
    # Pozycja kursora przed kliknięciem
    original_x, original_y = pyautogui.position()

    # Kliknięcie
    # print("Przycisk został kliknięty!")
    pyautogui.click(chosen_monitor.x + x_coord, chosen_monitor.y + y_coord)

    # Powrót kursora w pozycje przed kliknięciem
    pyautogui.moveTo(original_x, original_y)
    # print(short_key)
    if short_key: pyautogui.click(original_x, original_y)

def change_monitor():
    global chosen_monitor

    # Spróbuj uzyskać indeks monitora z wprowadzonego tekstu
    try:
        chosen_monitor_index = monitors_listbox.curselection()[0]
        chosen_monitor = monitors[chosen_monitor_index]
        # print (chosen_monitor)
    except (ValueError, IndexError):
        # print("Błąd: Nieprawidłowy indeks monitora.")
        return

root = tk.Tk()

# Pobierz informacje o monitorach
monitors = get_monitors()

# Ustawienie początkowego rozmiaru okna
root.geometry("150x200")  # Na przykład, szerokość=300, wysokość=200

# Przycisk do obsługi skrótu klawiaturowego
button_color = "#c4c4c4"
shortcut_button = tk.Button(root, text="Shortcut \nButton", command=handle_button_click, bg=button_color, borderwidth=5, relief="raised", font=('Arial', 10))
shortcut_button.pack(pady=10)

# Przypisanie skrótu klawiaturowego (Ctrl+Alt+K) do funkcji handle_shortcut
keyboard.add_hotkey('ctrl+alt+k', handle_button_click, args=(True,))

# Domyślna wartość pola tekstowego
default_value = tk.StringVar()
default_value.set("1")

# Lista monitorów jako widżet Listbox
monitors_listbox = tk.Listbox(root, selectmode=tk.SINGLE, exportselection=False, height=3)
for i, monitor in enumerate(monitors):
    monitors_listbox.insert(i, f"Monitor {i + 1}")
monitors_listbox.pack(pady=10)

# Wybierz jeden z monitorów (indeks 0, 1, 2, itd.)
chosen_monitor = monitors[1]
x_coord = chosen_monitor.width // 2
y_coord = chosen_monitor.height // 2

# Przycisk do zmiany monitora
change_monitor_button = tk.Button(root, text="Zmień monitor", command=change_monitor)
change_monitor_button.pack()

root.mainloop()