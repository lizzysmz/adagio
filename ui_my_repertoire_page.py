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
        self.sub_title_label = aw.Label(self.frame_main, text="Active Repertoire", font=("Courier", 16.5, "bold"))
        self.sub_title_label.grid(row=1, column=0, padx=(75,30), sticky="w")

        # Add button
        self.add_button = aw.Button(self.frame_main, name="Add button", widget_dictionary=self.button_fields,text="+ Add",button_type="Add")
        self.add_button.grid(row=1, column=0, sticky="e", padx=(0,60))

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
        self.repertoire_table.grid(row=2, column=0, padx=65, columnspan=2)

        # Table column names
        aw.Label(self.repertoire_table, text="Composer", bg_color="#F7F7F7").grid(row=0, column=0, padx=15, pady=3)
        aw.Label(self.repertoire_table, text="Piece", bg_color="#F7F7F7").grid(row=0, column=1, padx=15, pady=3)
        aw.Label(self.repertoire_table, text="Time practised", bg_color="#F7F7F7").grid(row=0, column=2, padx=15, pady=3)





    def grid(self, row, column):
        self.frame_main.grid(row=row, column=column)

    def lift(self):
        self.frame_main.lift()