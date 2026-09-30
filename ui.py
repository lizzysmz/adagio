import customtkinter as ctk
import adagio_widgets as aw
import logic

root = ctk.CTk()

root.title("Adagio")
root.geometry("1080x588")
ctk.set_appearance_mode("light")
root.configure(background="white")


class AppUI:
    def __init__(self, window):
        # Link page status logic to UI - status auto sets to "Home" upon launch
        self.current_page_status = logic.CurrentPageStatus()
        self.current_page = self.current_page_status.current_page
        # Sidebar frame

        self.frame_side_bar=ctk.CTkFrame(
            window,
            width=230,
            height=588,
            fg_color="white",
            bg_color="white",
            border_width=1,
            border_color="#E0E0E0",
            corner_radius=0
        )
        self.frame_side_bar.grid_propagate(False)
        self.frame_side_bar.grid(row=0,column=0)

        # Main page frame
        self.frame_main=ctk.CTkFrame(
            window,
            width=850,
            height=588,
            fg_color="white",
            bg_color="white",
            corner_radius=0
        )

        self.frame_main.grid_propagate(False)
        self.frame_main.grid(row=0, column=1)


        # Sidebar UI
        self.side_bar=SideBarUI(self.frame_side_bar)

        # New Practice UI
        self.new_practice_page = NewPracticePageUI(self.frame_main)
        self.new_practice_page.grid(row=0, column=0)

        # Past Practices UI
        self.past_practices_page = PastPracticesPageUI(self.frame_main)
        self.past_practices_page.grid(row=0, column=0)

        # Home UI
        self.home_page = HomePageUI(self.frame_main)
        self.home_page.grid(row=0, column=0)



    def change_main_page(self, button_text):
        self.current_page = self.current_page_status.change_current_page_status(button_text)
        if self.current_page == "Home":
            self.home_page.lift()
            self.side_bar.home_button.configure(fg_color="#e4ebe1")
            self.side_bar.new_practice_button.configure(fg_color="white")
            self.side_bar.past_practices_button.configure(fg_color="white")
            # Removes save confirmation pop-up if different page is selected
            if self.new_practice_page.frame_save_confirmation is not None:
                self.new_practice_page.close_pop_up(self.new_practice_page.frame_save_confirmation)
        if self.current_page == "New Practice":
            self.new_practice_page.lift()
            self.side_bar.home_button.configure(fg_color="white")
            self.side_bar.new_practice_button.configure(fg_color="#e4ebe1")
            self.side_bar.past_practices_button.configure(fg_color="white")
        if self.current_page == "Past Practices":
            self.past_practices_page.lift()
            self.side_bar.home_button.configure(fg_color="white")
            self.side_bar.new_practice_button.configure(fg_color="white")
            self.side_bar.past_practices_button.configure(fg_color="#e4ebe1")
            # Removes save confirmation pop-up if different page is selected
            if self.new_practice_page.frame_save_confirmation is not None:
                self.new_practice_page.close_pop_up(self.new_practice_page.frame_save_confirmation)



class SideBarUI:
    def __init__(self, window):
        # Sidebar title
        self.side_bar_title_label = ctk.CTkLabel(
            window,
            text="Adagio",
            font=("Courier", 30, "bold"),
            bg_color="white"
        )
        self.side_bar_title_label.grid(row=0, column=0, padx=30, pady=30, sticky="w")

        # Sidebar menu frame
        self.frame_side_menu = ctk.CTkFrame(window, width=204, fg_color="white")
        self.frame_side_menu.grid_propagate(False)
        self.frame_side_menu.grid(column=0, padx=12)

        self.menu_label = ctk.CTkLabel(
            self.frame_side_menu,
            text="Menu",
            font=("Courier", 17, "bold"),
            bg_color="white"
        )
        self.menu_label.grid(row=1, column=0, padx=20, pady=6, sticky="w")


        # Menu buttons
        self.home_button = aw.MenuButton(
            self.frame_side_menu,
            "Home",
            fg_color="#e4ebe1",
            command=lambda: ui.change_main_page("Home")
        )
        self.home_button.grid(row=2, column=0)
        self.new_practice_button = aw.MenuButton(
            self.frame_side_menu,
            "New Practice",
            command=lambda: ui.change_main_page("New Practice")
        )
        self.new_practice_button.grid(row=3, column=0)
        self.past_practices_button = aw.MenuButton(
            self.frame_side_menu,
            "Past Practices",
            command=lambda: ui.change_main_page("Past Practices")
        )
        self.past_practices_button.grid(row=4, column=0)

class NewPracticePageUI:
    def __init__(self, window):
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

        # Practice form frame
        self.frame_form = ctk.CTkFrame(
            self.frame_main_new_practice,
            width=750,
            height=309,
            fg_color="white",
            border_width=1,
            border_color="#E0E0E0",
            corner_radius=25
        )
        self.frame_form.grid_propagate(False)
        self.frame_form.columnconfigure((0, 5), minsize=20, weight=1)
        self.frame_form.rowconfigure((0, 5), minsize=20, weight=1)
        self.frame_form.columnconfigure((1, 2, 3, 4), minsize=177.5, weight=1)
        self.frame_form.rowconfigure((1, 2, 3, 4), minsize=67.25, weight=1)
        self.frame_form.grid(row=1, column=0, padx=50)

        # Practice form UI
        ## Dictionary which contains all input fields (used for saving data)
        self.user_input_fields={}

        ## Variable for confirmation pop-up
        self.frame_save_confirmation = None

        ## UI fields
        self.date_label = aw.Label(self.frame_form, "Date:")
        self.date_label.grid(row=1, column=1)
        self.date_entry = aw.Entry(self.frame_form, "Date", obj=self)
        self.date_entry.grid(row=1, column=2)

        self.practice_time_label = aw.Label(self.frame_form, "Practice Time:")
        self.practice_time_label.grid(row=1, column=3)
        self.practice_time_entry = aw.Entry(self.frame_form, "Time", width=100, obj=self)
        self.practice_time_entry.grid(row=1, column=4)
        self.mins_label = aw.Label(self.frame_form, "mins")
        self.mins_label.grid(row=1, column=4, sticky="e")

        self.composer_label = aw.Label(self.frame_form, "Composer:")
        self.composer_label.grid(row=2, column=1)
        self.composer_entry = aw.Entry(self.frame_form, "Composer", obj=self)
        self.composer_entry.grid(row=2, column=2)

        self.piece_label = aw.Label(self.frame_form, "Piece:")
        self.piece_label.grid(row=2, column=3)
        self.piece_entry = aw.Entry(self.frame_form, "Piece", obj=self)
        self.piece_entry.grid(row=2, column=4)

        self.scales_label = aw.Label(self.frame_form, "Scales:")
        self.scales_label.grid(row=3, column=1)
        self.scales_checkbox = aw.CheckBox(self.frame_form, "Scales", obj=self, command = lambda: self.show_scales_practiced(self.user_input_fields, self.frame_form))
        self.scales_checkbox.grid(row=3, column=2)
        self.scales_practiced_label = aw.Label(self.frame_form, "Scales Practiced:")

        self.scales_practiced_entry = aw.Entry(self.frame_form, "Scales Practiced", obj=self)

        self.sight_reading_label = aw.Label(self.frame_form, "Sight Reading:")
        self.sight_reading_label.grid(row=4, column=1)
        self.sight_reading_checkbox = aw.CheckBox(self.frame_form, "Sight Reading", obj=self)
        self.sight_reading_checkbox.grid(row=4, column=2)

        self.save_button = aw.Button(self.frame_form, text="Save", command=self.save_button)
        self.save_button.grid(row=4, column=4, pady=(30,0))

    def show_scales_practiced(self, widget_list, window):
        outcome = logic.scales_practiced_logic(widget_list)
        if outcome == 1:
            self.scales_practiced_label.grid(row=3, column=3)
            self.scales_practiced_entry.grid(row=3, column=4)

        if outcome == 0:
            self.scales_practiced_label.grid_remove()
            self.scales_practiced_entry.grid_remove()
            self.scales_practiced_entry.input.set("")
        window.update_idletasks()

    def save_button(self):
        logic.save_new_practice_data(self.user_input_fields)
        self.clear_input_fields()
        self.save_confirmation(self.frame_form)

    def clear_input_fields(self):
        for widget in self.user_input_fields.values():
            if widget.type == "entry":
                widget.input.set("")
            if widget.type == "checkbox":
                widget.input.set(0)
                self.show_scales_practiced(self.user_input_fields, self.frame_form)

    def close_pop_up(self,pop_up):
        pop_up.destroy()
        for widget in self.user_input_fields.values():
            if widget.type == "entry":
                widget.entry.configure(state="normal")
            if widget.type == "checkbox":
                widget.checkbox.configure(state="normal")

    def save_confirmation(self, window):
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
        self.frame_save_confirmation.grid(row=2, column=2, columnspan=2, rowspan=2)

        aw.Label(
            self.frame_save_confirmation,
            text="Practice saved!"
        ).grid(row=0, column=0, padx=(72,0), pady=(30,0))
        aw.Button(
            self.frame_save_confirmation,
            text="Close",
            command=lambda: self.close_pop_up(self.frame_save_confirmation)
        ).grid(row=1, column=0, padx=(0,27), pady=(15,0))

        for widget in self.user_input_fields.values():
            if widget.type == "entry":
                widget.entry.configure(state="disabled")
            if widget.type == "checkbox":
                widget.checkbox.configure(state="disabled")





    def grid(self, row, column):

        self.frame_main_new_practice.grid(row=row, column=column)

    def lift(self):
        self.frame_main_new_practice.lift()

class HomePageUI:
    def __init__(self, window):
        # Main screen frame
        self.frame_main_home = ctk.CTkFrame(
            window,
            width=850,
            height=588,
            fg_color="white",
            bg_color="white",
            corner_radius=0
        )
        self.frame_main_home.grid_propagate(False)


        # Page title
        self.page_title_label = ctk.CTkLabel(self.frame_main_home, text="Home", font=("Courier", 20, "bold"), bg_color="white")
        self.page_title_label.grid(row=0, column=0, padx=65, pady=(50,20), sticky="w")

    #grid methods
    def grid(self, row, column):
        self.frame_main_home.grid(row=row, column=column)

    def lift(self):
        self.frame_main_home.lift()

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

ui = AppUI(root)

root.mainloop()
