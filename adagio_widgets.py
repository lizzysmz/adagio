import customtkinter as ctk

class CheckBox:
    def __init__(self, window, name, widget_dictionary, state="normal", text="", command=None):
        widget_dictionary[name]=self
        self.name = name
        self.type = "checkbox"
        self.input = ctk.IntVar()
        self.checkbox = ctk.CTkCheckBox(
            window,
            command=command,
            variable=self.input,
            checkbox_height=20,
            checkbox_width=20,
            text=text,
            border_color="#E0E0E0",
            border_width=1,
            fg_color="#d3d9d0",
            hover_color="#E0E0E0",
            checkmark_color="white",
            state=state
        )

    def grid(self, row, column, padx=(75,0), pady=(15,15), sticky="w"):
        self.checkbox.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

    def read_only(self):
        self.checkbox.configure(state="disabled", fg_color="#F7F7F7")

    def edit_state(self):
        self.checkbox.configure(state="normal", fg_color="#d3d9d0")

class Entry:
    def __init__(self, window, name, widget_dictionary, state="normal",width=170):
        widget_dictionary[name]=self
        self.name = name
        self.type = "entry"
        self.input = ctk.StringVar()
        self.entry = ctk.CTkEntry(
            window,
            textvariable=self.input,
            border_color="#E0E0E0",
            border_width=1,
            fg_color="white",
            bg_color="white",
            font=("Courier", 15),
            corner_radius= 10,
            width=width,
            height=35,
            state=state,
            placeholder_text=self.input.get(),
            placeholder_text_color="black"
        )

    def grid(self, row, column, padx=(15,15), pady=(15, 15), sticky="w"):
        self.entry.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

    def grid_remove(self):
        self.entry.grid_remove()

    def configure(self, state="normal"):
        self.entry.configure(state=state)

    def after(self, ms, func):
        self.entry.after(ms=ms, func=func)

    def read_only(self):
        self.entry.configure(state="disabled", fg_color="#F7F7F7")

    def edit_state(self):
        self.entry.configure(state="normal", fg_color="white")

class Label:
    def __init__(self, window, text, font=("Courier", 15),bg_color="white"):
        self.label = ctk.CTkLabel(
            window,
            text=text,
            font=font,
            bg_color=bg_color
        )

    def grid(self, row, column, padx=(15,15), pady=(15, 15), sticky="w"):
        self.label.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

    def grid_remove(self):
        self.label.grid_remove()

class Button:
    def __init__(self, window, name, widget_dictionary,text, button_type, command=None, width=75):
        widget_dictionary[name] = self
        self.button_type = button_type
        self.button = ctk.CTkButton(
            window,
            command=command,
            width=width,
            height=25,
            fg_color="white",
            font=("Courier", 14),
            text_color="black",
            text=text,
            border_color="#E0E0E0",
            border_width=1,
            hover_color="#e4ebe1"
        )

    def grid(self, row, column, padx=(15, 15), pady=(15, 15), sticky="e"):
        self.button.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

    def lift(self):
        self.button.lift()

    def configure(self,width):
        self.button.configure(width)

    def read_only(self):
        self.button.configure(state="disabled", fg_color="#F7F7F7")

    def edit_state(self):
        self.button.configure(state="normal", fg_color="white")

class MenuButton:
    def __init__(self, window, text, command=None, fg_color="white"):
        self.button = ctk.CTkButton(
            window,
            command=command,
            width=170,
            height=35,
            fg_color=fg_color,
            text=text,
            anchor="w",
            font=("Courier", 15),
            text_color="black",
            hover_color="#e4ebe1"
        )

    def grid(self, row, column, padx=(20, 0), pady=(0, 0),  sticky="w"):
        self.button.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

    def configure(self, fg_color):
        self.button.configure(fg_color=fg_color)


