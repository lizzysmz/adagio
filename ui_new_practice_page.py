import adagio_widgets as aw
import customtkinter as ctk
import logic

class NewPracticePageUI:
    def __init__(self, window):
        ## Dictionary which contain widgets for later reference
        self.user_input_fields = {}        # Entry and checkbox fields
        self.button_fields = {}            # Buttons

        ## Variable for confirmation pop-up
        self.frame_save_confirmation = None

        # Main screen frame
        self.frame_main_new_practice = ctk.CTkFrame(
            window,
            width=850,
            height=588,
            fg_color="white",
            bg_color="white",
            corner_radius=0
        )
        self.frame_main_new_practice.grid_propagate(False)


        # Page title
        self.page_title_label = ctk.CTkLabel(self.frame_main_new_practice, text="New Practice", font=("Courier", 20, "bold"), bg_color="white")
        self.page_title_label.grid(row=0, column=0, padx=65, pady=(50,20), sticky="w")

        # Date/ time frame
        self.frame_date_time = ctk.CTkFrame(
            self.frame_main_new_practice,
            width=750,
            height=75,
            fg_color="white",
            border_width=1,
            border_color="#E0E0E0",
            corner_radius=25
        )
        self.frame_date_time.grid_propagate(False)
        self.frame_date_time.columnconfigure((0, 8), minsize=20, weight=1)
        self.frame_date_time.columnconfigure(1, minsize=50, weight=1)
        self.frame_date_time.columnconfigure(2, minsize=144, weight=1)
        self.frame_date_time.columnconfigure(3, minsize=130, weight=1)
        self.frame_date_time.columnconfigure(4, minsize=80, weight=1)
        self.frame_date_time.columnconfigure((5,6,7), minsize=60, weight=1)
        self.frame_date_time.rowconfigure((0, 2), minsize=5, weight=1)

        self.frame_date_time.grid(row=1, column=0, padx=50, pady=(0, 30))

        ## Date/time UI
        self.date_label = aw.Label(self.frame_date_time, "Date:")
        self.date_label.grid(row=1, column=1, padx=5)
        self.date_entry = aw.Entry(self.frame_date_time, "Date", widget_dictionary=self.user_input_fields, width=120)
        self.date_entry.input.set(logic.calculate_date())
        self.date_entry.grid(row=1, column=2, padx=(5,30))

        self.practice_time_label = aw.Label(self.frame_date_time, "Practice Time:")
        self.practice_time_label.grid(row=1, column=3, padx=5)
        self.practice_time_entry = aw.Entry(self.frame_date_time, "Time", width=95, widget_dictionary=self.user_input_fields)
        self.practice_time_entry.read_only()
        self.practice_time_entry.input.set("00:00:00")
        self.practice_time_entry.grid(row=1, column=4, padx=5)

        self.stop_button = aw.Button(self.frame_date_time, text="Stop", name="Timer stop", widget_dictionary=self.button_fields, width=60, button_type="Timer button", command=lambda: logic.stop_stopwatch(self.practice_time_entry, self.start_button))
        self.stop_button.grid(row=1, column=5, padx=5)
        self.start_button = aw.Button(self.frame_date_time, text="Start", name="Timer start", widget_dictionary=self.button_fields, width=60, button_type="Timer button", command=lambda: logic.start_stopwatch(self.practice_time_entry.input, self.practice_time_entry, self.stop_button))
        self.start_button.grid(row=1, column=5, padx=5)
        self.reset_button = aw.Button(self.frame_date_time, text="Reset", name="Timer reset", widget_dictionary=self.button_fields,width=60, button_type="Timer button", command=lambda: logic.reset_stopwatch(self.practice_time_entry.input,self.start_button))
        self.reset_button.grid(row=1, column=6, padx=5)
        self.edit_button = aw.Button(self.frame_date_time, text="Edit", name="Timer edit", widget_dictionary=self.button_fields, width=60, button_type="Timer button", command = lambda: logic.edit_stopwatch(self.practice_time_entry, self.start_button))
        self.edit_button.grid(row=1, column=7, padx=5)

        # Practice info frame
        self.frame_practice_info = ctk.CTkFrame(
            self.frame_main_new_practice,
            width=750,
            height=230,
            fg_color="white",
            border_width=1,
            border_color="#E0E0E0",
            corner_radius=25
        )
        self.frame_practice_info.grid_propagate(False)
        self.frame_practice_info.columnconfigure((0, 5), minsize=20, weight=1)
        self.frame_practice_info.rowconfigure((0, 5), minsize=15, weight=1)
        self.frame_practice_info.columnconfigure((1, 2, 3, 4), minsize=177.5, weight=1)
        self.frame_practice_info.rowconfigure((1, 2, 3, 4), minsize=67.25, weight=1)
        self.frame_practice_info.grid(row=2, column=0, padx=50)

        # Practice form info UI
        self.composer_label = aw.Label(self.frame_practice_info, "Composer:")
        self.composer_label.grid(row=1, column=1)
        self.composer_entry = aw.Entry(self.frame_practice_info, "Composer", widget_dictionary=self.user_input_fields)
        self.composer_entry.grid(row=1, column=2)

        self.piece_label = aw.Label(self.frame_practice_info, "Piece:")
        self.piece_label.grid(row=1, column=3)
        self.piece_entry = aw.Entry(self.frame_practice_info, "Piece", widget_dictionary=self.user_input_fields)
        self.piece_entry.grid(row=1, column=4)

        self.scales_label = aw.Label(self.frame_practice_info, "Scales:")
        self.scales_label.grid(row=2, column=1)
        self.scales_checkbox = aw.CheckBox(self.frame_practice_info, "Scales", widget_dictionary=self.user_input_fields, command = lambda: self.show_scales_practiced(self.user_input_fields, self.frame_date_time))
        self.scales_checkbox.grid(row=2, column=2)
        self.scales_practiced_label = aw.Label(self.frame_practice_info, "Scales Practiced:")

        self.scales_practiced_entry = aw.Entry(self.frame_practice_info, "Scales Practiced", widget_dictionary=self.user_input_fields)

        self.sight_reading_label = aw.Label(self.frame_practice_info, "Sight Reading:")
        self.sight_reading_label.grid(row=3, column=1)
        self.sight_reading_checkbox = aw.CheckBox(self.frame_practice_info, "Sight Reading", widget_dictionary=self.user_input_fields)
        self.sight_reading_checkbox.grid(row=3, column=2)

        self.save_button = aw.Button(self.frame_main_new_practice, text="Save", name="Save", widget_dictionary=self.button_fields, button_type="Save button", command=self.save_button)
        self.save_button.grid(row=3, column=0, pady=(15,0), padx=(0,50))

    def show_scales_practiced(self, widget_list, window):
        if (widget_list["Scales"]).input.get() == 1:
            self.scales_practiced_label.grid(row=2, column=3, padx=(15,0))
            self.scales_practiced_entry.grid(row=2, column=4)

        if (widget_list["Scales"]).input.get() == 0:
            self.scales_practiced_label.grid_remove()
            self.scales_practiced_entry.grid_remove()
            self.scales_practiced_entry.input.set("")
        window.update_idletasks()

    def save_button(self):
        logic.save_new_practice_data(self.user_input_fields)
        self.clear_input_fields()
        self.save_confirmation(self.frame_practice_info)

    def clear_input_fields(self):
        for widget in self.user_input_fields.values():
            if widget.name == "Date":
                self.date_entry.input.set(logic.calculate_date())
            if widget.name == "Time":
                logic.reset_stopwatch(self.practice_time_entry.input,self.start_button)
            if widget.type == "entry" and widget.name != "Date" and widget.name != "Time":
                widget.input.set("")
            if widget.type == "checkbox":
                widget.input.set(0)
                self.show_scales_practiced(self.user_input_fields, self.frame_date_time)

    def close_pop_up(self,pop_up):
        pop_up.destroy()
        for widget in self.user_input_fields.values():
            if widget.name == "Time":
                pass
            elif widget.type == "entry" or widget.type == "checkbox":
                widget.edit_state()
        for widget in self.button_fields.values():
            if widget.button_type == "Timer button" or widget.button_type == "Save button":
                widget.edit_state()

    def save_confirmation(self, window):
        # Pop-up frame
        self.frame_save_confirmation = ctk.CTkFrame(
            window,
            width=277,
            height=116,
            fg_color="white",
            bg_color="white",
            border_width=1,
            border_color="#E0E0E0",
            corner_radius=18
        )
        self.frame_save_confirmation.grid_propagate(False)
        self.frame_save_confirmation.grid(row=1, column=2, columnspan=2, rowspan=2)

        # Pop-up text and button
        aw.Label(
            self.frame_save_confirmation,
            text="Practice saved!"
        ).grid(row=0, column=0, padx=(72,0), pady=(30,0))
        aw.Button(
            self.frame_save_confirmation,
            name="Pop up close",
            text="Close",
            widget_dictionary=self.button_fields,
            button_type="Close button",
            command=lambda: self.close_pop_up(self.frame_save_confirmation)
        ).grid(row=1, column=0, padx=(0,27), pady=(15,0))

        # Set input fields to read-only
        for widget in self.user_input_fields.values():
            if widget.type == "entry" or widget.type == "checkbox":
                widget.read_only()

        for widget in self.button_fields.values():
            if widget.button_type == "Timer button" or widget.button_type == "Save button":
                widget.read_only()

    def grid(self, row, column):

        self.frame_main_new_practice.grid(row=row, column=column)

    def lift(self):
        self.frame_main_new_practice.lift()