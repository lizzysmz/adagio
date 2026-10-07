import adagio_widgets as aw
import customtkinter as ctk
# import logic

class MyRepertoirePageUI:
    def __init__(self, window):
        ## Dictionary which contain widgets for later reference
        self.user_input_fields = {}  # Entry and checkbox fields
        self.button_fields = {}  # Buttons

        # Main screen frame
        self.frame_main_repertoire = ctk.CTkFrame(
            window,
            width=850,
            height=588,
            fg_color="white",
            bg_color="white",
            corner_radius=0
        )
        self.frame_main_repertoire.grid_propagate(False)

        # Page title
        self.page_title_label = ctk.CTkLabel(self.frame_main_repertoire, text="My Repertoire",
                                             font=("Courier", 20, "bold"), bg_color="white")
        self.page_title_label.grid(row=0, column=0, padx=(65,0), pady=(50, 10), sticky="w")

        # Page sub-title
        self.sub_title_label = aw.Label(self.frame_main_repertoire,text="Active Repertoire", font=("Courier", 16.5, "bold"))
        self.sub_title_label.grid(row=1, column=0, padx=75, sticky="w")

    def grid(self, row, column):
        self.frame_main_repertoire.grid(row=row, column=column)

    def lift(self):
        self.frame_main_repertoire.lift()