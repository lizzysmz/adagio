import customtkinter as ctk

class CheckBox:
    def __init__(self, window, row, column, text="", padx=(75,0), pady=(15,15), command=None):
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
        self.checkbox.grid(row=row, column=column, padx=padx, pady=pady)

        self.configure = self.checkbox.configure



class Entry:
    def __init__(self, window, row, column, width=170,padx=(15,15), pady=(15,15)):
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
        self.entry.grid(row=row, column=column, padx=padx, pady=pady, sticky="w")

class FieldLabel:
    def __init__(self, window, text, row, column, padx=(15,15), pady=(15,15), sticky="w"):
        self.label = ctk.CTkLabel(window, text=text, font=("Courier", 15), bg_color="white")
        self.label.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

        self.grid_remove = self.label.grid_remove

class SaveButton:
    def __init__(self, window, row, column, padx=(15,15), pady=(15,15), sticky="e"):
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
        self.button.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)