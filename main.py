import customtkinter as ctk
from tkinter import filedialog, messagebox
from organizer import organize_images, create_zip

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("Screenshot Organizer Pro")
app.geometry("650x650")

days = [
    
    "sql"
]

selected_files = []

output_var = ctk.StringVar()

entries = {}


def select_images():

    global selected_files

    files = filedialog.askopenfilenames(

        title="Select Screenshots",

        filetypes=[
            ("Images", "*.png *.jpg *.jpeg")
        ]

    )

    if files:

        selected_files = list(files)

        image_label.configure(
            text=f"{len(selected_files)} screenshots selected"
        )


def browse_output():

    folder = filedialog.askdirectory()

    if folder:

        output_var.set(folder)


def organize():

    try:

        if len(selected_files) == 0:

            raise Exception(
                "Please select screenshots."
            )

        if output_var.get() == "":

            raise Exception(
                "Please choose an output folder."
            )

        counts = {}

        for day in days:

            counts[day] = int(entries[day].get())

        organize_images(

            selected_files,

            output_var.get(),

            counts

        )

        zipfile = create_zip(output_var.get())

        messagebox.showinfo(

            "Success",

            f"Completed Successfully!\n\nZIP:\n{zipfile}"

        )

    except Exception as e:

        messagebox.showerror(

            "Error",

            str(e)

        )


title = ctk.CTkLabel(

    app,

    text="Screenshot Organizer Pro",

    font=("Arial", 24, "bold")

)

title.pack(pady=20)


ctk.CTkButton(

    app,

    text="Select Screenshots",

    command=select_images,

    width=220,

    height=40

).pack()

image_label = ctk.CTkLabel(

    app,

    text="No screenshots selected"

)

image_label.pack(pady=10)


ctk.CTkLabel(

    app,

    text="Output Folder"

).pack()

ctk.CTkEntry(

    app,

    width=450,

    textvariable=output_var

).pack()

ctk.CTkButton(

    app,

    text="Browse",

    command=browse_output

).pack(pady=8)


frame = ctk.CTkFrame(app)

frame.pack(pady=20)

for day in days:

    row = ctk.CTkFrame(frame)

    row.pack(fill="x", pady=3)

    ctk.CTkLabel(

        row,

        text=day,

        width=120

    ).pack(side="left")

    entry = ctk.CTkEntry(

        row,

        width=80

    )

    entry.insert(0, "0")

    entry.pack(side="left")

    entries[day] = entry


ctk.CTkButton(

    app,

    text="ORGANIZE",

    command=organize,

    height=45,

    width=220,

    font=("Arial",16,"bold")

).pack(pady=25)

app.mainloop()