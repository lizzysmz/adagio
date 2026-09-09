import customtkinter as ctk

root = ctk.CTk()
root.title("Adagio")
root.geometry("1080x588")
ctk.set_appearance_mode("light")
root.config(bg="white")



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
        side_bar=SideBarUI(self.frame_side_bar)

        # New practice page UI
        new_practice_page=NewPracticePageUI(self.frame_main_screen)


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
        self.new_practice_button = MenuButton(self.frame_side_menu, "Past Practices", 4)


class MenuButton:
    def __init__(self, master, text, row):
        self.button = ctk.CTkButton(
            master,
            width=170,
            height=35,
            fg_color="white",
            text=text,
            anchor="w",
            font=("Courier", 15),
            text_color="black",
            hover_color="#F7F7F7"
        )
        self.button.grid(row=row, column=0, padx=20,pady=1, sticky="w")

class NewPracticePageUI:
    def __init__(self, window):
        self.page_title_label = ctk.CTkLabel(window, text="New Practice", font=("Courier", 20, "bold"), bg_color="white")
        self.page_title_label.grid(row=0, column=0, padx=50, pady=(50,30), sticky="w")



ui = AppUI(root)

root.mainloop()

