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
            placeholder_text= self.input.get(),
            placeholder_text_color="black"
        )

    def grid(self, row, column, padx=(15,15), pady=(15, 15), sticky="w"):
        self.entry.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

    def grid_remove(self):
        self.entry.grid_remove()

    def configure(self, placeholder_text, state="normal"):
        self.entry.configure(state=state, placeholder_text=placeholder_text)

    def lift(self):
        self.entry.lift()

    def after(self, ms, func):
        self.entry.after(ms=ms, func=func)

    def read_only(self):
        self.entry.configure(state="disabled", fg_color="#F7F7F7")

    def edit_state(self):
        self.entry.configure(state="normal", fg_color="white")

class Label:
    def __init__(self, window, text, font=("Courier", 15),bg_color="white"):
        self.text = text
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

class TableRow:
    def __init__(self, window, row_dictionary, row_number, widget_dictionary, width=500, height=40, ):
        self.row_number=row_number
        self.name= "Row " + str(self.row_number)
        row_dictionary[self.name] = self

        # Row frame
        self.row_frame=ctk.CTkFrame(
            window,
            width=width,
            height=height,
            fg_color="blue"
    )
        # Row frame config
        self.row_frame.propagate(False)
        self.row_frame.columnconfigure(0, minsize=200, weight=1)
        self.row_frame.columnconfigure(1, minsize=300, weight=1)
        self.row_frame.rowconfigure(self.row_number, minsize=50, weight=1)

        # Row entry fields
        self.composer_entry = Entry(self.row_frame, "composer_entry", widget_dictionary=widget_dictionary)
        self.composer_entry.entry.configure(height=30, width=165)
        self.piece_entry = Entry(self.row_frame, "piece_entry", widget_dictionary=widget_dictionary)
        self.piece_entry.entry.configure(height=30, width=285)

        # Row labels
        self.composer_label = Label(self.row_frame, text="")
        self.piece_label = Label(self.row_frame, text="")

        # Delete button
        self.delete_button = ctk.CTkButton(
            window,
            command= lambda: self.delete_command(row_dictionary),
            text="",
            width=25,
            height=25,
            fg_color="white",
            border_color="#E0E0E0",
            border_width=1,
            hover_color="#e4ebe1"
        )

    def grid_entry(self, row, padx=(8,0), pady=(10,6), sticky="w"):
        self.composer_entry.grid(row=row, column=0, padx=padx, pady=pady, sticky=sticky)
        self.piece_entry.grid(row=row, column=1, padx=padx, pady=pady, sticky=sticky)

    def grid_remove_entry(self):
        self.composer_entry.grid_remove()
        self.piece_entry.grid_remove()

    def grid_labels(self, row, padx=(19, 0), pady=9, sticky="w"):
        self.composer_label.grid(row=row, column=0, padx=padx, pady=pady, sticky=sticky)
        self.piece_label.grid(row=row, column=1, padx=padx, pady=pady, sticky=sticky)

    def grid_delete_button(self, row, padx=(19, 0), pady=(5,0), sticky="w"):
        self.delete_button.grid(row=row, column=1, padx=padx, pady=pady, sticky=sticky)

    def grid_remove_delete_button(self):
        self.delete_button.grid_remove()

    def grid_remove_labels(self):
        self.composer_label.grid_remove()
        self.piece_label.grid_remove()

    def edit_state(self, row, column=0, padx=0, pady=0):
        self.row_frame.grid(row=row, column=column, padx=padx, pady=pady)
        self.grid_entry(row)
        self.grid_delete_button(row)

    def read_only(self, row, column=0, padx=0, pady=0):
        self.row_frame.grid(row=row, column=column, padx=padx, pady=pady)
        self.grid_labels(row)
        self.grid_remove_delete_button()

    def delete_command(self, row_dictionary):
        del_row_number = self.row_number
        row_dictionary["Deleted row"] = row_dictionary[self.name]
        del row_dictionary[self.name]
        self.row_frame.grid_forget()
        self.grid_remove_delete_button()

        for row in row_dictionary.values():
            if row.row_number > del_row_number:
                row.row_number = row.row_number - 1
                row.name="Row " + str(row.row_number)
                #row.grid_remove_entry()
                #row.grid_remove_labels()
                #row.grid_remove_delete_button()
                #row.grid_labels(row=row.row_number)
                #row.grid_entry(row=row.row_number)
                #row.grid_delete_button(row=row.row_number)

        row_dictionary.pop("Deleted row")

        # Recreate dictionary with new keys
        # Figure out formatting issue
        # Change global self.row_number


        del self
