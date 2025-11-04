import tkinter as tk
from tkinter import messagebox

# --- Funções da janela sem borda e redimensionável ---
def start_move(event):
    root.x = event.x
    root.y = event.y

def stop_move(event):
    root.x = None
    root.y = None

def do_move(event):
    x = (event.x_root - root.x)
    y = (event.y_root - root.y)
    root.geometry(f"+{x}+{y}")

# Detectar redimensionamento manual
RESIZE_MARGIN = 8
is_resizing = False
resize_dir = None

def start_resize(event):
    global is_resizing, resize_dir
    x, y = event.x, event.y
    w, h = root.winfo_width(), root.winfo_height()

    if x >= w - RESIZE_MARGIN and y >= h - RESIZE_MARGIN:
        resize_dir = "both"
    elif x >= w - RESIZE_MARGIN:
        resize_dir = "x"
    elif y >= h - RESIZE_MARGIN:
        resize_dir = "y"
    else:
        resize_dir = None
    if resize_dir:
        is_resizing = True
        root.config(cursor="sizing")

def stop_resize(event):
    global is_resizing
    is_resizing = False
    root.config(cursor="arrow")

def do_resize(event):
    if not is_resizing:
        return
    w, h = root.winfo_width(), root.winfo_height()
    x, y = event.x_root, event.y_root
    geo = root.geometry()
    geo = geo.split("+")[0]
    width, height = map(int, geo.split("x"))

    if resize_dir == "both":
        root.geometry(f"{event.x}x{event.y}")
    elif resize_dir == "x":
        root.geometry(f"{event.x}x{height}")
    elif resize_dir == "y":
        root.geometry(f"{width}x{event.y}")

# --- CRUD ---
tasks = []
selected_index = None

def refresh_listbox():
    listbox_tasks.delete(0, tk.END)
    for i, task in enumerate(tasks):
        listbox_tasks.insert(tk.END, f"{i+1}. {task}")

def add_task():
    task = entry_task.get().strip()
    if task:
        tasks.append(task)
        entry_task.delete(0, tk.END)
        refresh_listbox()
    else:
        messagebox.showwarning("Aviso", "Digite uma tarefa antes de adicionar.")

def select_task(event):
    global selected_index
    if listbox_tasks.curselection():
        selected_index = listbox_tasks.curselection()[0]
        entry_task.delete(0, tk.END)
        entry_task.insert(0, tasks[selected_index])

def update_task():
    global selected_index
    if selected_index is not None:
        tasks[selected_index] = entry_task.get().strip()
        refresh_listbox()
        entry_task.delete(0, tk.END)
        selected_index = None
    else:
        messagebox.showinfo("Info", "Selecione uma tarefa para editar.")

def delete_task():
    global selected_index
    if selected_index is not None:
        del tasks[selected_index]
        refresh_listbox()
        entry_task.delete(0, tk.END)
        selected_index = None
    else:
        messagebox.showinfo("Info", "Selecione uma tarefa para excluir.")

def clear_all():
    global tasks
    if messagebox.askyesno("Confirmação", "Apagar todas as tarefas?"):
        tasks = []
        refresh_listbox()

def close_app():
    root.destroy()

# --- Interface ---
root = tk.Tk()
root.overrideredirect(True)  # sem bordas
root.geometry("350x400")
root.configure(bg="#fdfdfd")

# Permitir mover e redimensionar
root.bind("<ButtonPress-1>", start_move)
root.bind("<ButtonRelease-1>", stop_move)
root.bind("<B1-Motion>", do_move)
root.bind("<ButtonPress-3>", start_resize)   # botão direito começa resize
root.bind("<B3-Motion>", do_resize)          # arrasta botão direito pra redimensionar
root.bind("<ButtonRelease-3>", stop_resize)

# Barra superior
title_bar = tk.Frame(root, bg="#222", relief='raised', bd=0)
title_bar.pack(fill='x')

lbl_title = tk.Label(title_bar, text="📝 Minhas Tarefas", fg="white", bg="#222", pady=4)
lbl_title.pack(side='left', padx=10)

btn_close = tk.Button(title_bar, text="✕", bg="#222", fg="white", bd=0, command=close_app)
btn_close.pack(side='right', padx=10)

# Campo de entrada
entry_task = tk.Entry(root, font=("Arial", 12))
entry_task.pack(fill='x', padx=10, pady=10)

# Botões CRUD
frame_buttons = tk.Frame(root, bg="#fdfdfd")
frame_buttons.pack(pady=5)

btn_add = tk.Button(frame_buttons, text="➕ Adicionar", command=add_task)
btn_add.grid(row=0, column=0, padx=5)

btn_update = tk.Button(frame_buttons, text="✏️ Editar", command=update_task)
btn_update.grid(row=0, column=1, padx=5)

btn_delete = tk.Button(frame_buttons, text="🗑️ Excluir", command=delete_task)
btn_delete.grid(row=0, column=2, padx=5)

btn_clear = tk.Button(frame_buttons, text="🚮 Limpar tudo", command=clear_all)
btn_clear.grid(row=0, column=3, padx=5)

# Lista de tarefas
listbox_tasks = tk.Listbox(root, font=("Arial", 12), selectmode=tk.SINGLE)
listbox_tasks.pack(fill='both', expand=True, padx=10, pady=10)
listbox_tasks.bind("<<ListboxSelect>>", select_task)

root.mainloop()
