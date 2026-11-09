import adagio_widgets as aw
import customtkinter as ctk

import logic


# import logic

class MyRepertoirePageUI:
    def __init__(self, window):
        ## Dictionary which contain widgets for later reference
        self.user_input_fields = {}  # Entry and checkbox fields
        self.button_fields = {}  # Buttons
        self.row_objects = {} # Rows in table
        self.page_state = "Read only"

        ## Row counter
        self.row_number = 1

        # Main screen frame
        self.frame_main = ctk.CTkFrame(
            window,
            width=850,
            height=588,
            fg_color="white",
            bg_color="white",
            corner_radius=0
        )
        self.frame_main.grid_propagate(False)
        self.frame_main.columnconfigure(0, minsize=600, weight=1)
        self.frame_main.columnconfigure(1, minsize=200, weight=1)

        # Page title
        self.page_title_label = ctk.CTkLabel(self.frame_main, text="My Repertoire",
                                             font=("Courier", 20, "bold"), bg_color="white")
        self.page_title_label.grid(row=0, column=0, padx=(65,0), pady=(50, 10), sticky="w")

        # Page sub-title
        aw.Label(self.frame_main, text="Active Repertoire", font=("Courier", 16.5)).grid(row=1, column=0, padx=(75,30), sticky="w")

        # Repertoire table frame
        self.repertoire_table= ctk.CTkFrame(
            self.frame_main,
            width=800,
            bg_color="white",
            fg_color="white"
        )
        self.repertoire_table.grid(row=2, column=0, padx=65, columnspan=2)
        self.repertoire_table.propagate(False)
        self.repertoire_table.columnconfigure(0, minsize=500, weight=1)
        self.repertoire_table.columnconfigure(1, minsize=300, weight=1)


        # Hard coded header
        self.header_row=ctk.CTkFrame(
            self.repertoire_table,
            fg_color="#F7F7F7",
            bg_color="white",
            corner_radius=15
        )
        self.header_row.grid(row=0, column=0)
        self.header_row.propagate(False)
        self.header_row.columnconfigure(0, minsize=200, weight=1)
        self.header_row.columnconfigure(1, minsize=300, weight=1)

        # Table column names
        aw.Label(self.header_row, text="Composer", bg_color="#F7F7F7").grid(row=0, column=0, padx=15, pady=3)
        aw.Label(self.header_row, text="Piece", bg_color="#F7F7F7").grid(row=0, column=1, padx=15, pady=3)

        # Button frame
        self.frame_buttons = ctk.CTkFrame(self.frame_main, fg_color="white")
        self.frame_buttons.grid(row=3, column=0, sticky="e")

        # Save button
        self.save_button = aw.Button(
            self.frame_buttons,
            name="Save button",
            widget_dictionary=self.button_fields,
            text="Save",
            button_type="Table button",
            command= lambda: self.save_button_command(button="Save")
        )
        self.save_button.grid(row=0, column=0, sticky="e", padx=(0, 65), pady=(15, 0))

        # Close button
        self.close_button = aw.Button(
            self.frame_buttons,
            name="Close button",
            widget_dictionary=self.button_fields,
            text="Close",
            button_type="Table button",
            command=lambda: self.close_button_command(button="Close")
        )
        self.close_button.grid(row=0, column=0, sticky="e", padx=(0, 150), pady=(15, 0))


        # Add button
        self.add_button = aw.Button(
            self.frame_buttons,
            name="Add button",
            widget_dictionary=self.button_fields,
            text="+ Add",
            button_type="Table button",
            command= lambda: self.add_button_command(button="Add")
        )
        self.add_button.grid(row=0, column=0, sticky="e", padx=(0,65), pady=(15,0))

        # Edit button
        self.edit_button = aw.Button(
            self.frame_buttons,
            name="Edit button",
            widget_dictionary=self.button_fields,
            text="Edit",
            button_type="Table button",
            command=lambda: self.edit_button_command(window, "Edit")
        )
        self.edit_button.grid(row=0, column=0, sticky="e", padx=(0, 150), pady=(15, 0))

    def display_repertoire(self):
        pass
        # Reviews repertoire dictionary (load data) to create TableRow objects of existing repertoire

    def add_button_command(self, button):
        self.page_state=logic.mr_edit_state(self, button)
        self.row = aw.TableRow(self.repertoire_table, name="Row " + str(self.row_number), row_number=self.row_number, row_dictionary=self.row_objects, widget_dictionary=self.user_input_fields)
        self.row.edit_state(row=self.row_number)
        self.row_number += 1

        self.close_button.lift()
        self.save_button.lift()

    def save_button_command(self, button):
        self.page_state = logic.mr_edit_state(self, button)
        for row in self.row_objects.values():
            if row.name == "Row " + str(row.row_number):
                row.grid_remove_entry()
                row.composer_label.label.configure(text=row.composer_entry.input.get())
                row.composer_label.text = row.composer_entry.input.get()
                row.piece_label.label.configure(text=row.piece_entry.input.get())
                row.piece_label.text = row.piece_entry.input.get()
                row.grid_labels(row=row.row_number)
                row.grid_remove_delete_button()


        self.edit_button.lift()
        self.add_button.lift()

    def edit_button_command(self, window, button):
        self.page_state=logic.mr_edit_state(self, button)
        for row in self.row_objects.values():
            row.composer_entry.lift()
            row.piece_entry.lift()
            row.composer_entry.configure(placeholder_text="")
            row.piece_entry.configure(placeholder_text="")
            row.grid_entry(row=row.row_number)
            row.grid_delete_button(row=row.row_number)

        self.close_button.lift()
        self.save_button.lift()
        window.update_idletasks()

    def close_button_command(self, button):
        if self.page_state=="Edit all":
            for row in self.row_objects.values():
                row.composer_entry.input.set(row.composer_label.text)
                row.piece_entry.input.set(row.piece_label.text)
                row.grid_remove_entry()
                row.grid_remove_delete_button()

        if self.page_state=="Edit current row":
            for row in self.row_objects.values():
                if row.name == "Row " + str(self.row_number-1):
                    row.row_frame.grid_forget()
                    row.delete_button.grid_forget()
            self.row_objects.pop("Row " + str(self.row_number-1))
            self.row_number -= 1



        self.page_state = logic.mr_edit_state(self, button)

        self.edit_button.lift()
        self.add_button.lift()

    def grid(self, row, column):
        self.frame_main.grid(row=row, column=column)

    def lift(self):
        self.frame_main.lift()