import tkinter as tk
import cypher
from pathlib import Path
from tkinter import filedialog


class App:
    def __init__(self, root):
        self.root = root
        self.lines = []           # расшифрованные строки
        self.current_path = None  # что открыли/куда сохраняли
        self.build_ui()

    def build_ui(self):
        self.root.title("Шифр Цезаря")
        self.root.geometry("820x640")
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(3, weight=3)
        self.root.rowconfigure(5, weight=1)

        tk.Button(text="Загрузить файл",
                  command=self.load_file).grid(column=0, columnspan=2, row=0)
        tk.Label(text="Данные из файла:").grid(column=0, columnspan=2, row=1)

        self.output_window = tk.Text(height=18,
                                     width=70,
                                     wrap="none",
                                     state="disabled",
                                     font=("TkFixedFont", 11))
        self.output_window.grid(column=0, columnspan=2, row=3, sticky="nsew")
        tk.Label(text="Добавить данные:").grid(column=0, columnspan=2, row=4)
        self.input_window = tk.Text(height=5, width=70, wrap="none",
                                    font=("TkFixedFont", 11))
        self.input_window.grid(column=0, columnspan=2, row=5, sticky="nsew")
        tk.Button(text="Добавить",
                  command=lambda: None).grid(column=0,
                                             columnspan=2,
                                             row=6)
        tk.Button(text="Зашифровать и сохранить",
                  command=lambda: None).grid(column=0, row=7)
        self.status = tk.Label(text="готово", anchor="w",
                               relief="sunken", bd=1)
        self.status.grid(row=8, column=0, columnspan=2, sticky="ew")

    def load_file(self):
        path = filedialog.askopenfilename(parent=self.root,
                                          initialdir=Path(__file__).parent,
                                          initialfile="encrypt.txt",
                                          filetypes=[
                                              ("Текстовые файлы", "*.txt"),
                                              ("Все файлы", "*.*")],)
        if not path:
            return

        try:
            text = Path(path).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            self.set_status("не удалось открыть файл")
            return

        raw_lines = text.splitlines()

        bad = find_invalid_line(raw_lines)
        if bad is not None:
            self.set_status(f"файл содержит недопустимые \
                символы на строке №{bad}")
            return

        self.lines = [cypher.decrypt(line) for line in raw_lines]
        self.current_path = path
        self.show_lines()
        self.set_status(f"загружено {len(self.lines)} строк")

    def save_file(self):
        ...
    # add_line, save_file — позже

    def set_status(self, text):
        self.status.config(text=text)

    def show_lines(self):
        self.output_window.configure(state="normal")
        self.output_window.delete("1.0", "end")
        self.output_window.insert("1.0", "\n".join(self.lines))
        self.output_window.configure(state="disabled")


def find_invalid_line(lines):
    allowed = set(cypher.RING)
    for number, line in enumerate(lines, start=1):
        unnecessary = set(line) - allowed
        if unnecessary:
            return number
    return None


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
