import customtkinter as ctk
import adagio_widgets as aw
#import logic

root = ctk.CTk()

root.title("Adagio")
root.geometry("1080x588")
ctk.set_appearance_mode("light")
root.configure(background="white")

""""
def test_callback(variable_name, index, operation):
    if page_status.get() == "New Practice":
        ui.new_practice_page.new_practice_grid()
    if page_status.get() != "New Practice":
        ui.new_practice_page.new_practice_grid_remove()

page_status.trace_add("write", test_callback)
"""

class AppUI:
    def __init__(self, window):
        # Sidebar frame
        self.frame_side_bar=ctk.CTkFrame(
            window,
            width=230,
            height=588,
            fg_color="white",
            border_width=1,
            border_color="#E0E0E0",
            corner_radius=0
        )
        self.frame_side_bar.grid_propagate(False)
        self.frame_side_bar.grid(row=0,column=0)

        # Main page frame
        self.frame_main_page=ctk.CTkFrame(
            window,
            width=850,
            height=588,
            fg_color="white",
            bg_color="white",
            corner_radius=0
        )

        self.frame_main_page.grid_propagate(False)
        self.frame_main_page.grid(row=0, column=1)


        # Sidebar UI
        self.side_bar=SideBarUI(self.frame_side_bar)

        # New practice page UI

        self.new_practice_page = NewPracticePageUI(self.frame_main_page)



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
            bg_color="white")
        self.menu_label.grid(row=1, column=0, padx=20, pady=6, sticky="w")



        # Menu buttons
        self.home_button = MenuButton(self.frame_side_menu, "Home", 2)
        self.new_practice_button = MenuButton(self.frame_side_menu, "New Practice", 3)
        self.past_practice_button = MenuButton(self.frame_side_menu, "Past Practices", 4)





class NewPracticePageUI:
    def __init__(self, window):
        # Main screen frame
        self.frame_new_practice_screen = ctk.CTkFrame(
            window,
            width=850,
            height=588,
            fg_color="white",
            bg_color="white",
            corner_radius=0
        )
        self.frame_new_practice_screen.grid_propagate(False)


        # Page title
        self.page_title_label = ctk.CTkLabel(self.frame_new_practice_screen, text="New Practice", font=("Courier", 20, "bold"), bg_color="white")
        self.page_title_label.grid(row=0, column=0, padx=65, pady=(50,20), sticky="w")

        # Practice form frame
        self.frame_new_practice = ctk.CTkFrame(
            self.frame_new_practice_screen,
            width=750,
            height=309,
            fg_color="white",
            border_width=1,
            border_color="#E0E0E0",
            corner_radius=25
        )
        self.frame_new_practice.grid_propagate(False)
        self.frame_new_practice.columnconfigure((0,5), minsize=20, weight=1)
        self.frame_new_practice.rowconfigure((0,5), minsize=20, weight=1)
        self.frame_new_practice.columnconfigure((1,2,3,4), minsize=177.5, weight=1)
        self.frame_new_practice.rowconfigure((1,2,3,4), minsize=67.25, weight=1)
        self.frame_new_practice.grid(row=1, column=0, padx=50)

        # Practice form UI
        self.date_label = aw.FieldLabel(self.frame_new_practice, "Date:")
        self.date_label.grid(row=1, column=1)
        self.date_entry = aw.Entry(self.frame_new_practice)
        self.date_entry.grid(row=1, column=2)

        self.practice_time_label = aw.FieldLabel(self.frame_new_practice, "Practice Time:")
        self.practice_time_label.grid(row=1, column=3)
        self.practice_time_entry = aw.Entry(self.frame_new_practice, width=100)
        self.practice_time_entry.grid(row=1, column=4)
        self.practice_time_entry.input = ctk.IntVar()
        self.mins_label  = aw.FieldLabel(self.frame_new_practice, "mins")
        self.mins_label.grid(row=1, column=4, sticky="e")

        self.composer_label = aw.FieldLabel(self.frame_new_practice, "Composer:")
        self.composer_label.grid(row=2, column=1)
        self.composer_entry = aw.Entry(self.frame_new_practice)
        self.composer_entry.grid(row=2, column=2)

        self.piece_label = aw.FieldLabel(self.frame_new_practice, "Piece:")
        self.piece_label.grid(row=2, column=3)
        self.piece_entry = aw.Entry(self.frame_new_practice)
        self.piece_entry.grid(row=2, column=4)

        self.scales_label = aw.FieldLabel(self.frame_new_practice, "Scales:")
        self.scales_label.grid(row=3, column=1)
        self.scales_checkbox = aw.CheckBox(self.frame_new_practice, command=self.scales_yes_command)
        self.scales_checkbox.grid(row=3, column=2)
        self.scales_practiced_label = None
        self.scales_practiced_entry = None

        self.sight_reading_label = aw.FieldLabel(self.frame_new_practice, "Sight Reading:")
        self.sight_reading_label.grid(row=4, column=1)
        self.sight_reading_checkbox = aw.CheckBox(self.frame_new_practice)
        self.sight_reading_checkbox.grid(row=4, column=2)

        self.save_button = aw.SaveButton(self.frame_new_practice)
        self.save_button.grid(row=4, column=4, pady=(30,0))

        self.frame_new_practice_screen.grid(row=0, column=0)

    # Linking logic to UI

    def scales_yes_command(self):
        if self.scales_checkbox.input.get() == 1:
            self.scales_practiced_label = aw.FieldLabel(self.frame_new_practice, "Scales Practiced:", 3, 3, padx=(15, 0))
            self.scales_practiced_entry = aw.Entry(self.frame_new_practice, 3, 4)

        if self.scales_checkbox.input.get() == 0:
            self.scales_practiced_label.grid_remove()
            self.scales_practiced_entry.grid_remove()



    def new_practice_grid(self):
        self.frame_new_practice_screen.grid(row=0, column=0)

    def new_practice_grid_remove(self):
        self.frame_new_practice_screen.grid_remove()



# Custom widgets

class MenuButton:
    def __init__(self, master,text, row, padx=(20,0),pady=(0,0)):
        self.button_text = text
        """"
        def page_status_command():
            global page_status
            if self.button_text == "Home":
                page_status.set("Home")
            if self.button_text == "New Practice":
                page_status.set("New Practice")
            if self.button_text == "Past Practices":
                page_status.set("Past Practices")
            print(page_status.get())
        """
        self.button = ctk.CTkButton(
            master,
            #command=page_status_command,
            width=170,
            height=35,
            fg_color="white",
            text=text,
            anchor="w",
            font=("Courier", 15),
            text_color="black",
            hover_color="#e4ebe1"
        )

        self.button.grid(row=row, column=0, padx=padx, pady=pady, sticky="w")


ui = AppUI(root)

root.mainloop()
