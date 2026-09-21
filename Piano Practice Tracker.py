import tkinter as tk

root = tk.Tk()
root.configure(bg="white")
root.title("Practice Partner")

# Load past data into practice_data list
import json

with open(".venv/archive/practice_data.json", "r") as practice_data_file:
    if practice_data_file.read() != "":
        practice_data_file.seek(0)
        practice_data=json.load(practice_data_file)
    else:
       practice_data=[]

### Global variables ###
application_state = "Application start"
record_scales_name_label = None
record_scales_name_entry = None
record_scales_name_input = tk.StringVar()
new_record = None
save_confirmation_label = tk.Label(root, text="")
record_error_label = tk.Label(root, text="")
save_date_error_label = tk.Label(root, text="")

### Functions ###
# Scales function to hide and unhide additional label & field
def scales_command():
    global record_scales_name_label
    global record_scales_name_entry
    global record_scales_name_input

    if  record_scales_yes.get() == 1:
        record_scales_name_label = tk.Label(
            new_record_frame,
            text="Scales practiced:",
            font=("Arial", 15),
            bg="white",
            fg="black"
        )
        record_scales_name_label.grid(
            row=4,
            column=2,
            padx=7,
            pady=7,
            sticky=tk.W
        )
        record_scales_name_entry = tk.Entry(
            new_record_frame,
            textvariable = record_scales_name_input,
            bg="white",
            fg="black",
            borderwidth=1,
            highlightthickness=0,
            insertbackground="black",
            relief="solid"
        )
        record_scales_name_entry.grid(
            row=4,
            column=3,
            padx=7,
            pady=7,
            sticky=tk.W
        )

    else:
        record_scales_name_label.grid_remove()
        record_scales_name_entry.grid_remove()

# New record save button function  - checks if fields are empty (gives error), saves user input into JSON file
#                                    (if populated), clears input, sets application state to "record saved"
#                                    displays confirmation message

def save_command():
    # Saving data
    global application_state
    global practice_data
    global new_record
    global record_date_input
    global save_confirmation_label
    global save_date_error_label

    if record_date_input.get() == "":
        # Displays error message if no date input
        save_date_error_label = tk.Label(
            new_record_frame,
            text="Please enter the date of the practice session",
            font=("Arial", 15, "italic"),
            bg="white",
            fg="black"
        )
        save_date_error_label.grid(
            row=6,
            column=1,
            columnspan=3,
            padx=7,
            pady=7,
        )
    if record_date_input.get() != "":
        # Save record
        if record_scales_yes.get() == 1:
            new_record = {"Date": record_date_input.get(),
                "Duration": record_time_input.get(),
                "Piece": record_piece_input.get(),
                "Composer": record_composer_input.get(),
                "Scales": record_scales_yes.get(),
                "Scales practiced": record_scales_name_input.get(),
                "Sight reading": record_sight_reading_yes.get()}
        else:
            new_record = {"Date": record_date_input.get(),
                "Duration": record_time_input.get(),
                "Piece": record_piece_input.get(),
                "Composer": record_composer_input.get(),
                "Scales": record_scales_yes.get(),
                "Scales practiced": "N/A",
                "Sight reading": record_sight_reading_yes.get()}
        practice_data.append(new_record)
        with open(".venv/archive/practice_data.json", "w") as new_practice_data_file:
            json.dump(practice_data, new_practice_data_file)

        # Clears fields after save
        record_date_input.set("")
        record_time_input.set("")
        record_piece_input.set("")
        record_composer_input.set("")
        if record_scales_yes.get() == 1:
            record_scales_name_input.set("")
            record_scales_name_label.grid_remove()
            record_scales_name_entry.grid_remove()
        record_scales_yes.set(0)
        record_sight_reading_yes.set(0)

        application_state = "Record saved"

        # Displays confirmation message
        save_confirmation_label = tk.Label(
            new_record_frame,
            text="Practice session saved!",
            font=("Arial", 15, "italic"),
            bg="white",
            fg="black"
        )
        save_confirmation_label.grid(
            row=6,
            column=2,
            columnspan=2,
            padx=7,
            pady=7,
            sticky=tk.W
        )



    # If fields are empty, does not save and removes any past save confirmation messages
    else:
        global record_error_label
        save_confirmation_label.grid_remove()

table_values=[]

# Date search command for past record
def search_command():
    global table_values
    # Deleting rows from past searches
    if table_values!=[]:
        for dict_data in table_values:
            for key, value in dict_data.items():
                if "label" in key:
                    value.grid_remove()
        table_values=[]

    # Displaying data for new search
    row=1
    with (open(".venv/archive/practice_data.json", "r") as practice_data_file):
        if practice_data_file.read() != "":
            practice_data_file.seek(0)
            practice_data_python=json.load(practice_data_file)
            for data in practice_data_python:
                if data["Date"] == search_date_input.get():
                    date = data["Date"]
                    date_label = tk.Label(table_frame, text=date)
                    date_label.grid(row=row, column=0, padx=7, pady=7)
                    composer = data["Composer"]
                    composer_label = tk.Label(table_frame, text=composer)
                    composer_label.grid(row=row, column=1, padx=7, pady=7)
                    piece= data["Piece"]
                    piece_label = tk.Label(table_frame, text=piece)
                    piece_label.grid(row=row, column=2, padx=7, pady=7)
                    scales= data["Scales"]
                    scales_label = tk.Label(table_frame, text=scales)
                    scales_label.grid(row=row, column=3, padx=7, pady=7)
                    scales_practiced=data["Scales practiced"]
                    scales_practiced_label = tk.Label(table_frame, text=scales_practiced)
                    scales_practiced_label.grid(row=row, column=4, padx=7, pady=7)
                    sight_reading = data["Sight reading"]
                    sight_reading_label = tk.Label(table_frame, text=sight_reading)
                    sight_reading_label.grid(row=row, column=5, padx=7, pady=7)
                    time_practiced = data["Duration"]
                    time_practiced_label = tk.Label(table_frame, text=time_practiced)
                    time_practiced_label.grid(row=row, column=6, padx=7, pady=7)

                    table_values.append({
                        "Date": date,
                        "Date label":date_label,
                        "Composer": composer,
                        "Composer label":composer_label,
                        "Piece": piece,
                        "Piece label":piece_label,
                        "Scales": scales,
                        "Scales label":scales_label,
                        "Scales practiced":scales_practiced,
                        "Scales practiced label":scales_practiced_label,
                        "Sight reading":sight_reading,
                        "Sight reading label":sight_reading_label,
                        "Time practiced": int(time_practiced),
                        "Time practiced label":time_practiced_label
                    })
                    row = row+1
            if row>1:
                total_time_label = tk.Label(table_frame, text="Total time:", font="bold")
                total_time_label.grid(row=row+1, column=5, padx=7, pady=7)
                time_practiced_list = []
                for row_data in table_values:
                    time_practiced = row_data["Time practiced"]
                    time_practiced_list.append(time_practiced)
                time_practiced_total=sum(time_practiced_list)
                total_time_value_label = tk.Label(table_frame, text=time_practiced_total)
                total_time_value_label.grid(row=row+1, column=6, padx=7, pady=7)
                table_values.append({"Total time label": total_time_label, "Total time value label: total_time_value_label": total_time_value_label})



# Clearing the confirmation message once the user changes input
def save_messages_clear_command(variable_name, index, operation):
    global application_state

    if (record_date_input.get() != ""
    or record_time_input.get() != ""
    or record_piece_input.get() != ""
    or record_composer_input.get() != ""
    or record_scales_name_input.get() != ""
    or record_scales_yes.get() !=0
    or record_sight_reading_yes.get() != 0):
        application_state = "New record"

    if application_state == "New record":
        save_confirmation_label.grid_remove()
        save_date_error_label.grid_remove()


### Configuration ###

# Welcome label at top of page
welcome_label = tk.Label(
    root,
    text="Welcome!",
    font=("Arial", 20, "bold"),
    bg = "white",
    fg = "black"
)

welcome_label.grid(
    row=0,
    column=0,
    padx=10,
    pady= (13, 7),
    sticky=tk.W
)

### Log a new practice session section ###

new_record_frame = tk.Frame(
    root,
    highlightbackground="black",
    highlightthickness = 1.5,
    bg = "white"
)

new_record_frame.grid(
    row=1,
    column=0,
    padx=7,
    pady=7,
    sticky=tk.W
)

# Sub-menu label for adding new practice record
new_record_label = tk.Label(
    new_record_frame,
    text="Log a new practice session",
    font=("Arial", 15, "bold"),
    bg = "white",
    fg = "black"
)
new_record_label.grid(
    row=1,
    column=0,
    padx=(7, 400),
    pady=7,
    columnspan=7,
    sticky=tk.W
)

# Practice records fields
record_date_label = tk.Label(
    new_record_frame,
    text="Date of practice:",
    font=("Arial", 15),
    bg="white", fg=
    "black"
)
record_date_label.grid(
    row=2,
    column=0,
    padx=7,
    pady=10,
    sticky=tk.W
)
record_date_input = tk.StringVar()
record_date_input.trace_add("write", save_messages_clear_command)
record_date_entry = tk.Entry(
    new_record_frame,
    textvariable = record_date_input,
    bg="white",
    fg="black",
    borderwidth=1,
    highlightthickness=0,
    insertbackground="black",
    relief="solid"
)
record_date_entry.grid(
    row=2,
    column=1,
    padx=7,
    pady=7,
    sticky=tk.W
)

record_time_label = tk.Label(
    new_record_frame,
    text="Time practiced:",
    font=("Arial", 15),
    bg = "white",
    fg = "black"
)
record_time_label.grid(
    row=2,
    column=2,
    padx=(7, 20),
    pady=7,
    sticky=tk.W
)
record_time_input = tk.StringVar()
record_time_input.trace_add("write", save_messages_clear_command)
record_time_entry = tk.Entry(
    new_record_frame,
    textvariable = record_time_input,
    bg="white",
    fg="black",
    borderwidth=1,
    highlightthickness=0,
    insertbackground="black",
    relief="solid"
)
record_time_entry.grid(
    row=2,
    column=3,
    padx=7,
    pady=7,
    sticky=tk.W,
)

record_piece_label = tk.Label(
    new_record_frame,
    text="Piece:",
    font=("Arial", 15),
    bg = "white",
    fg = "black"
)
record_piece_label.grid(
    row=3,
    column=0,
    padx=7,
    pady=10,
    sticky=tk.W
)
record_piece_input = tk.StringVar()
record_piece_input.trace_add("write", save_messages_clear_command)
record_piece_entry = tk.Entry(
    new_record_frame,
    textvariable = record_piece_input,
    bg="white",
    fg="black",
    borderwidth=1,
    highlightthickness=0,
    insertbackground="black",
    relief="solid"
)
record_piece_entry.grid(
    row=3,
    column=1,
    padx=7,
    pady=7,
    sticky=tk.W
)

record_composer_label = tk.Label(
    new_record_frame,
    text="Composer:",
    font=("Arial", 15),
    bg = "white",
    fg = "black"
)
record_composer_label.grid(
    row=3,
    column=2,
    padx=7,
    pady=7,
    sticky=tk.W
)
record_composer_input = tk.StringVar()
record_composer_input.trace_add("write", save_messages_clear_command)
record_composer_entry = tk.Entry(
    new_record_frame,
    textvariable = record_composer_input,
    bg="white",
    fg="black",
    borderwidth=1,
    highlightthickness=0,
    insertbackground="black",
    relief="solid"
)
record_composer_entry.grid(
    row=3,
    column=3,
    padx=7,
    pady=7,
    sticky=tk.W
)

record_scales_label = tk.Label(
    new_record_frame,
    text="Scales practiced:",
    font=("Arial", 15),
    bg = "white",
    fg = "black"
)
record_scales_label.grid(
    row=4,
    column=0,
    padx=7,
    pady=10,
    sticky=tk.W
)
record_scales_yes = tk.IntVar()
record_scales_yes.trace_add("write", save_messages_clear_command)
record_scales_name_input.trace_add("write", save_messages_clear_command)
record_scales_checkbox = tk.Checkbutton(
    new_record_frame,
    variable= record_scales_yes,
    command=scales_command,
    bg="white"
)
record_scales_checkbox.grid(
    row=4,
    column=1,
    padx=7,
    pady=7,
    sticky=tk.W
)

record_sight_reading_label = tk.Label(
    new_record_frame,
    text="Sight reading:",
    font=("Arial", 15),
    bg = "white",
    fg = "black"
)
record_sight_reading_label.grid(
    row=5,
    column=0,
    padx=7,
    pady=10,
    sticky=tk.W
)
record_sight_reading_yes = tk.IntVar()
record_sight_reading_yes.trace_add("write", save_messages_clear_command)
record_sight_reading_checkbox = tk.Checkbutton(
    new_record_frame,
    variable = record_sight_reading_yes,
    bg = "white",
    fg = "black"
)
record_sight_reading_checkbox.grid(
    row=5,
    column=1,
    padx=7,
    pady=7,
    sticky=tk.W
)

record_save_button = tk.Button(
    new_record_frame,
    command = save_command,
    text = "Save",
    font=("Arial", 13),
    bg = "white",
    fg = "black",
    borderwidth=1,
    highlightthickness=0,
    highlightbackground="white",
    highlightcolor="white"
)
record_save_button.grid(
    row=6,
    column=3,
    padx=7,
    pady=7,
    sticky=tk.E,
)

### Find past practice sessions ###

search_record_frame = tk.Frame(
    root,
    bg="white",
    highlightbackground="black",
    highlightthickness=1.5
)
search_record_frame.grid(
    row=7,
    column=0,
    padx=7,
    pady=7,
    sticky=tk.W
)

# Sub-menu label for finding past practice record
search_record_label = tk.Label(
    search_record_frame,
    text="Find a past practice session",
    font=("Arial", 15, "bold"),
    bg="white",
    fg="black"
)
search_record_label.grid(
    row=0,
    column=0,
    padx=(7, 400),
    pady=7,
    columnspan=7,
    sticky=tk.W)

# Date search fields
search_date_label = tk.Label(
    search_record_frame,
    text="Date:",
    font=("Arial", 15),
    bg="white",
    fg="black"
)
search_date_label.grid(
    row=1,
    column=0,
    padx=7,
    pady=10,
    sticky=tk.W)
search_date_input = tk.StringVar()
search_date_entry = tk.Entry(
    search_record_frame,
    textvariable = search_date_input,
    bg="white",
    fg="black",
    borderwidth=1,
    highlightthickness=0,
    insertbackground="black",
    relief="solid"
)
search_date_entry.grid(
    row=1,
    column=1,
    padx=7,
    pady=7,
    sticky=tk.W
)

search_button = tk.Button(
    search_record_frame,
    text="Search",
    command= search_command,
    font=("Arial", 13),
    bg="white",
    fg="black",
    borderwidth=1,
    highlightthickness=0,
    highlightbackground="white",
    highlightcolor="white"
)
search_button.grid(
    row=1,
    column=2,
    padx=7,
    pady=7,
    sticky=tk.W
)

table_frame = tk.Frame(
    search_record_frame,
    borderwidth=1,
    bg="white"
)
table_frame.grid(
    row=2,
    column=0,
    padx=7,
    pady=7
)

table_date_label=tk.Label(
    table_frame,
    text="Date",
    bg="white",
    fg="black")
table_date_label.grid(
    row=0,
    column=0,
    padx=7,
    pady=7,
    sticky=tk.W
)

table_composer_label=tk.Label(
    table_frame,
    text="Composer",
    bg="white",
    fg="black")
table_composer_label.grid(
    row=0,
    column=1,
    padx=7,
    pady=7,
    sticky=tk.W
)

table_piece_label=tk.Label(
    table_frame,
    text="Piece",
    bg="white",
    fg="black")
table_piece_label.grid(
    row=0,
    column=2,
    padx=7,
    pady=7,
    sticky=tk.W
)

table_scales_label=tk.Label(
    table_frame,
    text="Scales?",
    bg="white",
    fg="black")
table_scales_label.grid(
    row=0,
    column=3,
    padx=7,
    pady=7,
    sticky=tk.W
)

table_scales_practiced_label=tk.Label(
    table_frame,
    text="Scales practiced",
    bg="white",
    fg="black")
table_scales_practiced_label.grid(
    row=0,
    column=4,
    padx=7,
    pady=7,
    sticky=tk.W
)

table_sight_reading_label=tk.Label(
    table_frame,
    text="Sight reading?",
    bg="white",
    fg="black")
table_sight_reading_label.grid(
    row=0,
    column=5,
    padx=7,
    pady=7,
    sticky=tk.W
)

table_time_label=tk.Label(
    table_frame,
    text="Time practiced",
    bg="white",
    fg="black")
table_time_label.grid(
    row=0,
    column=6,
    padx=7,
    pady=7,
    sticky=tk.W
)

test_data=[
    {
        "Date": "Test 1",
        "Time practiced": 1,
        "Piece": "Test 1",
        "Composer": "Test 1",
        "Scales": "Test 1",
        "Scales practiced": "Test 1",
        "Sight reading": "Test 1"
    },
    {
        "Date": "Test 1",
        "Time practiced": 2,
        "Piece": "Test 2",
        "Composer": "Test 2",
        "Scales": "Test 2",
        "Scales practiced": "Test 2",
        "Sight reading": "Test 2"
    }
]


root.mainloop()


