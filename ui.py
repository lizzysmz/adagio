import customtkinter as ctk
from customtkinter import CTkCheckBox

root = ctk.CTk()
root.title("Adagio")
root.geometry("1080x588")
ctk.set_appearance_mode("light")
root.config(bg="white")
page_status="Home"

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

        # Main screen frame
        self.frame_main_screen = ctk.CTkFrame(
            window,
            width=850,
            height=588,
            fg_color="white",
            corner_radius=0
        )
        self.frame_main_screen.grid_propagate(False)
        self.frame_main_screen.grid(row=0,column=1)

        # Sidebar UI
        self.side_bar=SideBarUI(self.frame_side_bar)


        # New practice page UI
        self.new_practice_page=NewPracticePageUI(self.frame_main_screen)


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
        # Page title
        self.page_title_label = ctk.CTkLabel(window, text="New Practice", font=("Courier", 20, "bold"), bg_color="white")
        self.page_title_label.grid(row=0, column=0, padx=65, pady=(50,20), sticky="w")

        # Practice form frame
        self.frame_new_practice = ctk.CTkFrame(
            window,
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
        self.date_label = FieldLabel(self.frame_new_practice, "Date:", 1, 1)
        self.date_entry = EntryField(self.frame_new_practice, 1, 2)
        self.practice_time_label = FieldLabel(self.frame_new_practice, "Practice Time:", 1, 3)
        self.practice_time_entry = EntryField(self.frame_new_practice, 1, 4, width=100)
        self.practice_time_entry.input = ctk.IntVar()
        self.composer_label = FieldLabel(self.frame_new_practice, "Composer:", 2, 1)
        self.composer_entry = EntryField(self.frame_new_practice, 2, 2)
        self.piece_label = FieldLabel(self.frame_new_practice, "Piece:", 2, 3)
        self.piece_entry = EntryField(self.frame_new_practice, 2, 4)
        self.scales_label = FieldLabel(self.frame_new_practice, "Scales:", 3, 1)
        self.scales_checkbox = CheckBoxField(self.frame_new_practice, row=3, column=2, command=self.scales_yes_command)
        self.sight_reading_label = FieldLabel(self.frame_new_practice, "Sight Reading:", 4, 1)
        self.sight_reading_checkbox = CheckBoxField(self.frame_new_practice, 4, 2)
        self.mins_label  = FieldLabel(self.frame_new_practice, "mins", 1, 4, sticky="e")
        self.scales_practiced_label = None
        self.scales_practiced_entry = None

        self.save_button = SaveButton(self.frame_new_practice, 4, 4, pady=(30,0))

    # Linking logic to UI

    def scales_yes_command(self):
        if self.scales_checkbox.input.get() == 1:
            self.scales_practiced_label = FieldLabel(self.frame_new_practice, "Scales Practiced:", 3, 3, padx=(15, 0))
            self.scales_practiced_entry = EntryField(self.frame_new_practice, 3, 4)

        if self.scales_checkbox.input.get() == 0:
            self.scales_practiced_label.grid_remove()
            self.scales_practiced_entry.grid_remove()

    if page_status == "New Practice":



# Custom widgets

class MenuButton:
    def __init__(self, master,text, row, padx=(20,0),pady=(0,0)):
        self.button_text = text
        def page_status_command():
            global page_status
            if self.button_text == "Home":
                page_status = "Home"
            if self.button_text == "New Practice":
                page_status = "New Practice"
            if self.button_text == "Past Practices":
                page_status = "Past Practices"
            print(page_status)

        self.button = ctk.CTkButton(
            master,
            command=page_status_command,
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









class FieldLabel:
    def __init__(self, window, text, row, column, padx=(15,15), pady=(15,15), sticky="w"):
        self.label = ctk.CTkLabel(window, text=text, font=("Courier", 15), bg_color="white")
        self.label.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)

        self.grid_remove = self.label.grid_remove

class EntryField:
    def __init__(self, window, row, column, width=170,padx=(15,15), pady=(15,15)):
        self.input = ctk.StringVar()
        self.entry = ctk.CTkEntry(
            window,
            textvariable=self.input,
            border_color="#E0E0E0",
            border_width=1,
            fg_color="#F7F7F7",
            font=("Courier", 15),
            width=width,
            height=35,
        )
        self.entry.grid(row=row, column=column, padx=padx, pady=pady, sticky="w")

        self.grid_remove = self.entry.grid_remove

class CheckBoxField:
    def __init__(self, window, row, column, text="", padx=(75,0), pady=(15,15), command=None):
        self.input = ctk.IntVar()
        self.checkbox = CTkCheckBox(
            window,
            variable=self.input,
            command=command,
            checkbox_height=20,
            checkbox_width=20,
            text=text,
            border_color="#E0E0E0",
            border_width=1,
            fg_color="#d3d9d0",
            hover_color="#E0E0E0",
            checkmark_color="white"
        )
        self.checkbox.grid(row=row, column=column, padx=padx, pady=pady)

        self.configure = self.checkbox.configure


class SaveButton:
    def __init__(self, window, row, column, padx=(15,15), pady=(15,15), sticky="e"):
        self.button = ctk.CTkButton(
            window,
            width=75,
            height=25,
            fg_color="white",
            font=("Courier", 14),
            text_color="black",
            text="Save",
            border_color="#E0E0E0",
            border_width=1,
            hover_color="#e4ebe1",
        )
        self.button.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky)






ui = AppUI(root)

root.mainloop()
