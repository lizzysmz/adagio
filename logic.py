import json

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


# Saving data

def save_new_practice_data(widget_list):
    new_practice_dict = {}
    for widget in widget_list:
        new_practice_dict.update({widget.name:widget.input.get()})

    with open("practice_data.json", "r") as past_practice_data:
        database=json.load(past_practice_data)
        database.append(new_practice_dict)
        json.dump(database, open("practice_data.json", "w"))


# Showing "Scales practiced" field if "Scales" checkbox is ticked
def scales_practiced_logic(widget_list):
    for x in widget_list:
        if x.name == "Scales":
            return x.input.get()
    return None
