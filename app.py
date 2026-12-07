import tkinter as tk

root = tk.Tk()
root.title("Шифр Цезаря")
root.geometry("820x640")
root.columnconfigure(0, weight=1)
root.rowconfigure(3, weight=3)
root.rowconfigure(5, weight=1)

tk.Button(text="Загрузить файл",
          command=lambda: None).grid(column=0, columnspan=2, row=0)
tk.Label(text="Данные из файла:").grid(column=0, columnspan=2, row=1)

output_window = tk.Text(height=18, width=70, wrap="word", state="disabled",
                        font=("TkFixedFont", 11))
output_window.grid(column=0, columnspan=2, row=3, sticky="nsew")
tk.Label(text="Добавить данные:").grid(column=0, columnspan=2, row=4)
input_window = tk.Text(height=5, width=70, wrap="word",
                       font=("TkFixedFont", 11))
input_window.grid(column=0, columnspan=2, row=5, sticky="nsew")
tk.Button(text="Добавить", command=lambda: None).grid(column=0,
                                                      columnspan=2, row=6)
tk.Button(text="Зашифровать и сохранить", command=lambda: None).grid(column=0,
                                                                     row=7)
status = tk.Label(root, text="готово", anchor="w", relief="sunken", bd=1)
status.grid(row=8, column=0, columnspan=2, sticky="ew")

root.mainloop()
