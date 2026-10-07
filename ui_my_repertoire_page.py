import adagio_widgets as aw
import customtkinter as ctk
# import logic

class MyRepertoirePageUI:
    def __init__(self, window):
        ## Dictionary which contain widgets for later reference
        self.user_input_fields = {}  # Entry and checkbox fields
        self.button_fields = {}  # Buttons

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

        # Page title
        self.page_title_label = ctk.CTkLabel(self.frame_main, text="My Repertoire",
                                             font=("Courier", 20, "bold"), bg_color="white")
        self.page_title_label.grid(row=0, column=0, padx=(65,0), pady=(50, 10), sticky="w")

        # Page sub-title
        aw.Label(self.frame_main, text="Active Repertoire", font=("Courier", 16.5)).grid(row=1, column=0, padx=(75,30), sticky="w")

        # Repertoire table
        self.repertoire_table= ctk.CTkFrame(
            self.frame_main,
            width=650,
            height=35,
            fg_color="#F7F7F7",
            corner_radius=15
        )
        self.repertoire_table.grid_propagate(False)
        self.repertoire_table.columnconfigure((0,2), minsize=150, weight=1)
        self.repertoire_table.columnconfigure(1, minsize=250, weight=1)
        self.repertoire_table.grid(row=2, column=0, padx=65)

        # Table column names
        aw.Label(self.repertoire_table, text="Composer", bg_color="#F7F7F7").grid(row=0, column=0, padx=15, pady=3)
        aw.Label(self.repertoire_table, text="Piece", bg_color="#F7F7F7").grid(row=0, column=1, padx=15, pady=3)
        aw.Label(self.repertoire_table, text="Time practised", bg_color="#F7F7F7").grid(row=0, column=2, padx=15, pady=3)

        # Button frame
        self.frame_buttons = ctk.CTkFrame(self.frame_main, fg_color="white")
        self.frame_buttons.grid(row=3, column=0, sticky="e")

        # Save button
        self.save_button = aw.Button(
            self.frame_buttons,
            name="Save button",
            widget_dictionary=self.button_fields,
            text="Save",
            button_type="Table button"
        )
        self.save_button.grid(row=0, column=0, sticky="e", padx=(0, 65), pady=(15, 0))

        self.close_button = aw.Button(
            self.frame_buttons,
            name="Close button",
            widget_dictionary=self.button_fields,
            text="Close",
            button_type="Table button"
        )
        self.close_button.grid(row=0, column=0, sticky="e", padx=(0, 150), pady=(15, 0))


        # Add button
        self.add_button = aw.Button(
            self.frame_buttons,
            name="Add button",
            widget_dictionary=self.button_fields,
            text="+ Add",
            button_type="Table button"
        )
        self.add_button.grid(row=0, column=0, sticky="e", padx=(0,65), pady=(15,0))

        # Edit button
        self.edit_button = aw.Button(
            self.frame_buttons,
            name="Edit button",
            widget_dictionary=self.button_fields,
            text="Edit",
            button_type="Table button"
        )
        self.edit_button.grid(row=0, column=0, sticky="e", padx=(0, 150), pady=(15, 0))

    def display_repertoire(self):
        pass
        # Reviews repertoire dictionary (load data) to create TableRow objects of existing repertoire

    def add_button(self):
        pass
        # Create new TableRow object
        # Call on 'edit' method of TableRow object
            # Change label to entry
            # Reviews repertoire dictionary to populate entry fields with any pre-populated values
        # Call on method (where does it live?) to move existing table rows and buttons down 1 row
        # Lift 'Close' (add row) and 'Save' buttons over 'Edit' and '+ Add' buttons

    def edit_button(self):
        pass
        # Calls 'edit' method on all existing TableRow objects
            # Change label to entry
            # Reviews repertoire dictionary to populate entry fields with any pre-populated values
        # Lift 'Close' (edit table) and 'Save' buttons over 'Edit' and '+ Add' buttons

    def close_add_row_button(self):
        pass
        # Deletes new TableRow object
        # Calls on method to move existing table rows and buttons up 1 row
        # Lift 'Edit' and '+ Add' buttons

    def close_edit_table_button(self):
        pass
        # Calls on 'read-only' method on all existing TableRow objects
            # Change entry to label
            # Doesn't save changes to values
            # Reviews repertoire dictionary to display labels
        # Lift 'Edit' and '+ Add' buttons

    def save_button(self):
        pass
        # Go through entry widgets, if there is data then save in repertoire dictionary
        # Dumps data
        # Calls on 'read-only' method on all existing TableRow objects
            # Change entry to label
            # Doesn't save changes to values
            # Reviews repertoire dictionary to display labels
            # If any TableRows have no input, delete row
        # Lift 'Edit' and '+ Add' buttons

    def grid(self, row, column):
        self.frame_main.grid(row=row, column=column)

    def lift(self):
        self.frame_main.lift()