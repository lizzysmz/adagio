import customtkinter as ctk

current_page=ctk.StringVar()

if current_page.get() == "":
    current_page.set("Home")

