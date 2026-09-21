# Current page status



class CurrentPageStatus:
    def __init__(self):
        self.current_page = "Home"

    def change_current_page_status(self, button):
        if button == "Home":
            self.current_page = "Home"
        if button == "New Practice":
            self.current_page="New Practice"
        if button == "Past Practices":
            self.current_page="Past Practices"
        return self.current_page

