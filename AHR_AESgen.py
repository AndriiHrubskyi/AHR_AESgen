import tkinter as tk
from tkinter import messagebox, filedialog
from Crypto.Random import get_random_bytes
import binascii
import pandas as pd
import os
import datetime
import tkinter.font

# Створення основного вікна програми
root = tk.Tk()
root.title("Генератор ключів AES-256 (by AHR) 0.12")
root.geometry("800x600")

# Змінні для зберігання ключів
keys = {}

# Змінна для радіо-кнопок вибору довжини ключа (в бітах)
key_length_var = tk.IntVar(value=256)  # Значення за замовчуванням: 256 біт


def generate_keys():
    """Генерує вказану кількість ключів AES-256 у HEX-форматі."""
    global keys
    global canvas

    try:
        num_keys_str = entry_num_keys.get()
        if not num_keys_str:
            messagebox.showwarning("Попередження", "Введіть кількість ключів.")
            return

        num_keys = int(num_keys_str)
        if num_keys <= 0:
            messagebox.showwarning("Попередження", "Кількість ключів має бути додатним числом.")
            return
    except ValueError:
        messagebox.showerror("Помилка", "Кількість ключів має бути числом.")
        return

    # Отримуємо обрану довжину ключа в бітах і конвертуємо її в байти
    key_length_bits = key_length_var.get()
    key_length_bytes = key_length_bits // 8

    for widget in scrollable_frame.winfo_children():
        widget.destroy()

    keys = {}

    for i in range(1, num_keys + 1):
        key_bytes = get_random_bytes(key_length_bytes)
        key_str = binascii.hexlify(key_bytes).decode('utf-8').upper()
        keys[f'Ключ {i}'] = key_str

        key_row_frame = tk.Frame(scrollable_frame)
        key_row_frame.pack(fill=tk.X, pady=5, padx=10)

        label = tk.Label(key_row_frame, text=f"Ключ {i}:")
        label.pack(side=tk.LEFT, padx=(0, 10))

        entry = tk.Entry(key_row_frame, width=70, fg='black')
        entry.insert(0, key_str)
        entry.config(state='readonly')

        entry.pack(side=tk.LEFT, expand=True, fill=tk.X)

        btn_copy = tk.Button(key_row_frame, text="Копіювати",
                             command=lambda e=entry: copy_key(e))
        btn_copy.pack(side=tk.LEFT, padx=(10, 0))

    canvas.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))

    messagebox.showinfo("Генерація ключів", f"{num_keys} ключів успішно згенеровано!")


def copy_key(entry_widget):
    """Копіює вказаний ключ у буфер обміну та змінює його вигляд."""
    key_value = entry_widget.get()
    try:
        root.clipboard_clear()
        root.clipboard_append(key_value)

        entry_widget.config(state='normal')
        entry_widget.delete(0, tk.END)
        entry_widget.insert(0, "✅ Копіювання успішно")
        entry_widget.config(state='readonly', fg='gray')

#        messagebox.showinfo("Копіювання", "Ключ скопійовано до буфера обміну!")
    except tk.TclError as e:
        messagebox.showerror("Помилка", f"Не вдалося скопіювати ключ: {e}")


def save_keys():
    """Зберігає згенеровані ключі в Excel-файл у вибрану користувачем папку."""
    if not keys:
        messagebox.showwarning("Попередження", "Спочатку згенеруйте ключі!")
        return

    directory_path = filedialog.askdirectory()
    if not directory_path:
        messagebox.showwarning("Відміна", "Вибір папки скасовано.")
        return

    try:
        df = pd.DataFrame(keys.items(), columns=['Назва ключа', 'Значення ключа'])

        current_time = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        file_name = f"AES_{key_length_var.get()}_HEX_{current_time}.xlsx"
        file_path = os.path.join(directory_path, file_name)

        df.to_excel(file_path, index=False)
        messagebox.showinfo("Збереження", f"Ключі успішно збережено у файл:\n{file_path}")
    except Exception as e:
        messagebox.showerror("Помилка збереження", f"Сталася помилка при збереженні: {e}")


#def close_app():
#    """Закриває програму."""
#    root.quit()


def show_help_window():
    """Створює вікно довідки з інформацією про версію та автора."""
    help_window = tk.Toplevel(root)
    help_window.title("Довідка")
    help_window.geometry("550x100")
    help_window.resizable(False, False)

    creator_label = tk.Label(help_window, text="Sumup : Програма створена на базі PyCryptodome 3.23.0, ", font=("Arial", 10))
    creator_label.pack(pady=1)
    creator_label = tk.Label(help_window, text="який використовує низькорівневі криптографічні примітиви. ", font=("Arial", 10))
    creator_label.pack(pady=1)

    version_label = tk.Label(help_window, text="Версія: 0.12", font=("Arial", 10))
    version_label.pack(pady=5)

    creator_label = tk.Label(help_window, text="Creator: AHR", font=("Arial", 10))
    creator_label.pack(pady=5)



# -------------------------------------------------------------------------------------------------

# Фрейм для елементів керування
frame_controls = tk.Frame(root)
frame_controls.pack(pady=10)

# Рядок 0: Кількість ключів та поле введення
label_num_keys = tk.Label(frame_controls, text="Кількість ключів:")
label_num_keys.grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)

entry_num_keys = tk.Entry(frame_controls, width=10)
entry_num_keys.grid(row=0, column=1, padx=5, pady=5, sticky=tk.W)
entry_num_keys.insert(0, "2")

# Рядок 1: Селектори довжини ключа
label_key_length = tk.Label(frame_controls, text="Довжина ключа (біт):")
label_key_length.grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)

frame_key_length = tk.Frame(frame_controls)
frame_key_length.grid(row=1, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W)

radio_256 = tk.Radiobutton(frame_key_length, text="256 (64 HEX)", variable=key_length_var, value=256)
radio_256.pack(side=tk.LEFT)

radio_192 = tk.Radiobutton(frame_key_length, text="192 (48 HEX)", variable=key_length_var, value=192)
radio_192.pack(side=tk.LEFT)

radio_128 = tk.Radiobutton(frame_key_length, text="128 (32 HEX)", variable=key_length_var, value=128)
radio_128.pack(side=tk.LEFT)

# Рядок 2: Кнопки
btn_generate = tk.Button(frame_controls, text="Згенерувати ключі", command=generate_keys)
btn_generate.grid(row=2, column=0, padx=5, pady=10, sticky=tk.W)

btn_save = tk.Button(frame_controls, text="Зберегти ключі", command=save_keys)
btn_save.grid(row=2, column=1, padx=5, pady=10, sticky=tk.W)

btn_help = tk.Button(frame_controls, text="Довідка", command=show_help_window)
btn_help.grid(row=2, column=2, padx=5, pady=10, sticky=tk.W)

#btn_exit = tk.Button(frame_controls, text="Закрити програму", command=close_app)
#btn_exit.grid(row=2, column=3, padx=5, pady=10, sticky=tk.W)

# Контейнер для прокрутки: Canvas + Frame
container_frame = tk.Frame(root)
container_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

canvas = tk.Canvas(container_frame)
scrollbar = tk.Scrollbar(container_frame, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")


def _on_mouse_wheel(event):
    canvas.yview_scroll(-1 * int(event.delta / 120), "units")


canvas.bind_all("<MouseWheel>", _on_mouse_wheel)

root.mainloop()