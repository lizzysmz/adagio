import customtkinter as ctk

class CheckBox:
    def __init__(self, window, text="", command=None):
        self.input = ctk.IntVar()
        self.checkbox = ctk.CTkCheckBox(
            window,
            variable=self.input,
            command=command,
            checkbox_height=20,
            checkbox_width=20,
            text=text,
            border_color="#E0E0E0",
            border_width=1,
            fg_color="#d3d9d0",
            hover_color="#E0E0E0",
            checkmark_color="white"
        )

    def grid(self, row, column, padx=(75,0), pady=(15,15), sticky="w"):
        self.checkbox.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

    def grid_remove(self):
        self.checkbox.grid_remove()



class Entry:
    def __init__(self, window, width=170):
        self.input = ctk.StringVar()
        self.entry = ctk.CTkEntry(
            window,
            textvariable=self.input,
            border_color="#E0E0E0",
            border_width=1,
            fg_color="#F7F7F7",
            font=("Courier", 15),
            width=width,
            height=35,
        )

    def grid(self, row, column, padx=(15,15), pady=(15, 15), sticky="w"):
        self.entry.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

    def grid_remove(self):
        self.entry.grid_remove()


class FieldLabel:
    def __init__(self, window, text):
        self.label = ctk.CTkLabel(window, text=text, font=("Courier", 15), bg_color="white")

    def grid(self, row, column, padx=(15,15), pady=(15, 15), sticky="w"):
        self.label.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

    def grid_remove(self):
        self.label.grid_remove()

class SaveButton:
    def __init__(self, window):
        self.button = ctk.CTkButton(
            window,
            width=75,
            height=25,
            fg_color="white",
            font=("Courier", 14),
            text_color="black",
            text="Save",
            border_color="#E0E0E0",
            border_width=1,
            hover_color="#e4ebe1",
        )

    def grid(self, row, column, padx=(15, 15), pady=(15, 15), sticky="e"):
        self.button.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

    def grid_remove(self):
        self.button.grid_remove()