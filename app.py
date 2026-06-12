import keyboard
import tkinter as tk

def apply():
    global blocks

    for h in blocks.values():
        keyboard.unhook(h)
    blocks.clear()

    for k in keys:
        if not vars[k].get():
            blocks[k] = keyboard.block_key(k)

keys = list("abcdefghijklmnopqrstuvwxyz0123456789")
vars = {}
blocks = {}
root = tk.Tk()
root.title("Key Limiter")

for i, k in enumerate(keys):
    vars[k] = tk.BooleanVar()
    tk.Checkbutton(root, text=k, variable=vars[k]).grid(row=i//6, column=i%6, sticky='w')

tk.Button(root, text="적용", command=apply).grid(row=len(keys)//6 + 1, column=0, columnspan=6)
root.mainloop()
