# import adagio_widgets as aw
import customtkinter as ctk
# import logic

class PastPracticesPageUI:
    def __init__(self, window):
        # Main screen frame
        self.frame_main_past_practices = ctk.CTkFrame(
            window,
            width=850,
            height=588,
            fg_color="white",
            bg_color="white",
            corner_radius=0
        )
        self.frame_main_past_practices.grid_propagate(False)

        # Page title
        self.page_title_label = ctk.CTkLabel(self.frame_main_past_practices, text="Past Practices", font=("Courier", 20, "bold"),
                                             bg_color="white")
        self.page_title_label.grid(row=0, column=0, padx=65, pady=(50, 20), sticky="w")

    # grid methods
    def grid(self, row, column):
        self.frame_main_past_practices.grid(row=row, column=column)

    def lift(self):
        self.frame_main_past_practices.lift()