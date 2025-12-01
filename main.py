import tkinter as tk

blablabla = [1,2,3]
columns = -1
rows = 0
rows += 1
gridrow = 0
gridcolumn = 0
window = tk.Tk()
window.geometry("400x300")
row1 = [1,2,3]
row2 = [4,5,6]
row3 = [7,8,9]
for n in row1:
    columns += 1
    if columns > 2:
        columns = 0
    f = tk.Frame(master = window, relief = "ridge", border = 3)
    f.grid(row=0, column = columns)
    l = tk.Label(f, text = n, fg = "green")
    l.pack()
for n in row2:
    columns += 1
    if columns > 2:
        columns = 0
    f = tk.Frame(master = window, relief = "ridge", border = 3)
    f.grid(row=1, column = columns)
    l = tk.Label(f, text = n, fg = "green")
    l.pack()
for n in row3:
    columns += 1
    if columns > 2:
        columns = 0
    f = tk.Frame(master = window, relief = "ridge", border = 3)
    f.grid(row=2, column = columns)
    l = tk.Label(f, text = n, fg = "green")
    l.pack()
window.mainloop()