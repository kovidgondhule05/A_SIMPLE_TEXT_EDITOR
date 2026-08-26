import tkinter as tk 
from tkinter import * 
from tkinter import filedialog
from tkinter import font
 
root = tk.Tk()
root.geometry("2000x1000" )
root.title("NOTE IT !")
root.config(bg="pink")

label = tk.Label(root, text = "NOTE IT!", font=("Arial",16,"bold"), bg = "lightblue", fg= "black")
label.pack()
text_info = None 
font_var = StringVar()
font_var.set("Arial")
size_var = IntVar()
size_var.set(12)    

def new_task():
    global text_info

    if text_info is None:
        text_info = Text(root, bg="white",
                 font=(font_var.get(), size_var.get()))
        text_info.pack(fill=BOTH, expand=True, padx=10, pady=(0, 10))

def clear_text():
    if text_info is not None:
        text_info.delete("1.0", END)

def saveFile():
    if text_info is None:
        return

    file = filedialog.asksaveasfile(
        defaultextension=".txt",
        filetypes=[
            ("Text files", "*.txt"),
            ("HTML files", "*.html"),
            ("All files", "*.*")
        ]
    )

    if file is None:
       file.write(text_info.get("1.0", END))
       file.close()

def edit_existing():
    global text_info

    file_path = filedialog.askopenfilename(
        title="Select a File",
        filetypes=[
            ("Text files", "*.txt"),
            ("HTML files", "*.html"),
            ("All files", "*.*")
        ]
    )

    if file_path:
        if text_info is None:
            new_task()

        with open(file_path, "r") as file:      
            content = file.read()
        text_info.delete("1.0", END)
        text_info.insert(END, content)  
    
def change_theme():     
    if text_info is not None:
       if text_info["bg"] == "white":
            text_info.config(bg="black", fg="white", insertbackground="white")
       else:
            text_info.config(bg="white", fg="black", insertbackground="black")

def change_font(*args):
    global text_info

    if text_info is not None:
       text_info.config(
            font=(font_var.get(), size_var.get())
        )

button_frame = Frame(root, bg="pink")
button_frame.pack(side=TOP, fill=X  , padx=10, pady=10)

Button(button_frame, text="Create New", width=12,
       command=new_task).pack(side=LEFT, padx=5)

Button(button_frame, text="Clear Text", width=12,
       command=clear_text).pack(side=LEFT, padx=5)

Button(button_frame, text="Save", width=12,
       command=saveFile).pack(side=LEFT, padx=5)

Button(button_frame, text="Edit Existing", width=12,
       command=edit_existing).pack(side=LEFT, padx=5)

Button(button_frame, text="Change Theme", width=12,
       command=change_theme).pack(side=LEFT, padx=5)

Label(button_frame, text="Font").pack(side=LEFT, padx=(20,5))

fonts = [
    "Arial",
    "Calibri",
    "Times New Roman",  
    "Courier New",
    "Comic Sans MS",
    "Georgia",
    "Verdana",
    "Helvetica"
]

OptionMenu(button_frame,
           font_var,
           *fonts,
           command=change_font).pack(side=LEFT)

Label(button_frame, text="Size").pack(side=LEFT, padx=(20,5))

Spinbox(button_frame,
        from_=8,
        to=72,
        width=5,
        textvariable=size_var,
        command=change_font).pack(side=LEFT)

Button(button_frame, text="Exit", width=12,
       command=root.destroy, bg = "red").pack(side=LEFT, padx=5)

mainloop()