import tkinter as tk

window = tk.Tk()
window.geometry('250x250')
window.title('Session 1')
icon = tk.PhotoImage(file="tkinter/walter-white.svg")
window.iconphoto(True, icon)

# Entry
entry = tk.Entry(window)
entry.pack(pady=10)

# function
def sayHello():
    name = entry.get()
    label.config(text='Hello ' + name)

# Button
button = tk.Button(window, text='SAY MY NAME!', command=sayHello)
button.pack(pady=10)

# Label
label = tk.Label(window)
label.pack(pady=20)

window.mainloop()