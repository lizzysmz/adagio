import customtkinter as ctk
import adagio_widgets as aw
import home_page_ui as h
import my_repertoire_page_ui as myr
import new_practice_page_ui as np
import past_practice_page_ui as pp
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

        # My Repertoire UI
        self.my_repertoire_page = myr.MyRepertoirePageUI(self.frame_main)
        self.my_repertoire_page.grid(row=0, column=0)

        # New Practice UI
        self.new_practice_page = np.NewPracticePageUI(self.frame_main)
        self.new_practice_page.grid(row=0, column=0)

        # Past Practices UI
        self.past_practices_page = pp.PastPracticesPageUI(self.frame_main)
        self.past_practices_page.grid(row=0, column=0)

        # Home UI
        self.home_page = h.HomePageUI(self.frame_main)
        self.home_page.grid(row=0, column=0)

    def change_main_page(self, button_text):
        self.current_page = self.current_page_status.change_current_page_status(button_text)
        if self.current_page == "Home":
            self.home_page.lift()
            self.side_bar.home_button.configure(fg_color="#e4ebe1")
            self.side_bar.my_repertoire_button.configure(fg_color="white")
            self.side_bar.new_practice_button.configure(fg_color="white")
            self.side_bar.past_practices_button.configure(fg_color="white")
            # Removes save confirmation pop-up if different page is selected
            if self.new_practice_page.frame_save_confirmation is not None:
                self.new_practice_page.close_pop_up(self.new_practice_page.frame_save_confirmation)
        if self.current_page == "My Repertoire":
            self.my_repertoire_page.lift()
            self.side_bar.home_button.configure(fg_color="white")
            self.side_bar.my_repertoire_button.configure(fg_color="#e4ebe1")
            self.side_bar.new_practice_button.configure(fg_color="white")
            self.side_bar.past_practices_button.configure(fg_color="white")
            # Removes save confirmation pop-up if different page is selected
            if self.new_practice_page.frame_save_confirmation is not None:
                self.new_practice_page.close_pop_up(self.new_practice_page.frame_save_confirmation)
        if self.current_page == "New Practice":
            self.new_practice_page.lift()
            self.side_bar.home_button.configure(fg_color="white")
            self.side_bar.my_repertoire_button.configure(fg_color="white")
            self.side_bar.new_practice_button.configure(fg_color="#e4ebe1")
            self.side_bar.past_practices_button.configure(fg_color="white")
        if self.current_page == "Past Practices":
            self.past_practices_page.lift()
            self.side_bar.home_button.configure(fg_color="white")
            self.side_bar.my_repertoire_button.configure(fg_color="white")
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

        self.my_repertoire_button = aw.MenuButton(
            self.frame_side_menu,
            "My Repertoire",
            command=lambda: ui.change_main_page("My Repertoire")
        )
        self.my_repertoire_button.grid(row=3, column=0)

        self.new_practice_button = aw.MenuButton(
            self.frame_side_menu,
            "New Practice",
            command=lambda: ui.change_main_page("New Practice")
        )
        self.new_practice_button.grid(row=4, column=0)

        self.past_practices_button = aw.MenuButton(
            self.frame_side_menu,
            "Past Practices",
            command=lambda: ui.change_main_page("Past Practices")
        )
        self.past_practices_button.grid(row=5, column=0)

ui = AppUI(root)

root.mainloop()
