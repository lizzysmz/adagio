import json
from pathlib import Path
from datetime import datetime

# Current page status
class CurrentPageStatus:
    def __init__(self):
        self.current_page = "Home"

    def change_current_page_status(self, button):
        if button == "Home":
            self.current_page = "Home"
        if button == "My Repertoire":
            self.current_page="My Repertoire"
        if button == "New Practice":
            self.current_page="New Practice"
        if button == "Past Practices":
            self.current_page="Past Practices"
        return self.current_page


# Saving new practice data
def save_new_practice_data(widget_list):
    new_practice_dict = {}
    for widget in widget_list.values():
        new_practice_dict.update({widget.name:widget.input.get()})

    abs_path=Path("/Users/lizzysormaz/PycharmProjects/PianoPracticeTracker/dist/User Data/practice_data.json")
    with open(abs_path, "r") as past_practice_data:
        database=json.load(past_practice_data)
        database.append(new_practice_dict)
        json.dump(database, open(abs_path, "w"))

def calculate_date():
    today = datetime.today()
    return today.strftime("%d%/%m/%Y")


# Stopwatch
running = False
counter = -3600

def stopwatch(time_entry_input, time_entry_widget):
    global counter
    if running:
        x = datetime.fromtimestamp(counter)
        time_entry_input.set(x.strftime("%H:%M:%S"))
        counter += 1
        time_entry_widget.after(1000, lambda: stopwatch(time_entry_input, time_entry_widget))

def start_stopwatch(time_entry_input, time_entry_widget, stop_button):
    global running
    running=True
    stopwatch(time_entry_input, time_entry_widget)
    stop_button.lift()
    time_entry_widget.read_only()

def stop_stopwatch(time_entry_widget, start_widget):
    global running
    running = False
    start_widget.lift()
    time_entry_widget.read_only()

def reset_stopwatch(time_entry_input, start_widget):
    global running
    running = False
    global counter
    counter = -3600
    time_entry_input.set("00:00:00")
    start_widget.lift()

def edit_stopwatch(time_entry_widget, start_widget):
    global running
    running = False
    start_widget.lift()
    time_entry_widget.edit_state()


## My Repertoire page: edit state
def mr_edit_state(self, button):
    if button == "Save":
        self.page_state="Read only"
    if button == "Edit":
        self.page_state="Edit all"
    if button == "Add":
        self.page_state="Edit current row"
    if button == "Close":
        self.page_state="Read only"
    return self.page_state
