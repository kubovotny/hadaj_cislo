import tkinter as tk


class Aplikacia:
    def __init__(self, root, on_number_callback=None):
        self.root = root
        self.on_number_callback = on_number_callback

        self.root.title("Zadávanie čísel")
        self.root.geometry("300x500")

        # Zoznam zadaných čísel
        self.history = []
        self.history_label = tk.Label(root, text="", font=("Arial", 14))
        self.history_label.pack(pady=10)

        # Spodný panel – bude úplne dole
        bottom_frame = tk.Frame(root)
        bottom_frame.pack(side="bottom", fill="x", pady=20)

        # Entry
        self.entry = tk.Entry(bottom_frame, width=15, font=("Arial", 14))
        self.entry.pack(side="left", padx=10)

        # Tlačidlo dole
        self.btn = tk.Button(
            bottom_frame,
            text="Skúsiť",
            font=("Arial", 14),
            command=self._on_click
        )
        self.btn.pack(side="left")

        self.entry.bind("<KeyRelease>", self._validate)
        self.btn.config(state="disabled")

    def _validate(self, event=None):
        if self.entry.get().isdigit():
            self.btn.config(state="normal")
        else:
            self.btn.config(state="disabled")

    def _on_click(self):
        text = self.entry.get()
        if not text.isdigit():
            return

        num = int(text)
        self.entry.delete(0, tk.END)
        self.btn.config(state="disabled")

        self.history.append(num)
        self.history_label.config(text=", ".join(map(str, self.history)))

        if self.on_number_callback:
            self.on_number_callback(num)


# DEMO
if __name__ == "__main__":
    root = tk.Tk()
    app = Aplikacia(root, print)
    root.mainloop()
