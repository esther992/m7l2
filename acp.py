from tkinter import *
from datetime import date

# Create window
root = Tk()
root.title("Age Calculator App")
root.geometry("400x400")

# Function to calculate age
def calculate_age():
    name = entry_name.get()
    day = int(entry_day.get())
    month = int(entry_month.get())
    year = int(entry_year.get())

    today = date.today()

    age = today.year - year

    if (today.month, today.day) < (month, day):
        age = age - 1

    result.config(text="Hello " + name + "!\nYour age is " + str(age) + " years.")

# Heading
Label(root, text="Age Calculator", font=("Arial", 14)).pack(pady=10)

# Frame for labels and entries
frame = Frame(root)
frame.pack()

Label(frame, text="Name").grid(row=0, column=0, padx=10, pady=5)
entry_name = Entry(frame)
entry_name.grid(row=0, column=1)

Label(frame, text="Date").grid(row=1, column=0, padx=10, pady=5)
entry_day = Entry(frame)
entry_day.grid(row=1, column=1)

Label(frame, text="Month").grid(row=2, column=0, padx=10, pady=5)
entry_month = Entry(frame)
entry_month.grid(row=2, column=1)

Label(frame, text="Year").grid(row=3, column=0, padx=10, pady=5)
entry_year = Entry(frame)
entry_year.grid(row=3, column=1)

# Button
Button(root, text="Calculate Age", command=calculate_age).pack(pady=15)

# Result Label
result = Label(root, text="", fg="blue")
result.pack()

root.mainloop()