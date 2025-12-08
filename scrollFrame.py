import tkinter as tk

# so this is a frame that has the frame in it that we want to refer to
# the frame that we want to refer to is on the canvas
# the scrollbar also exists in the outer frame
class scrollFrame(tk.Frame):
    def __init__(s, container, *args, **kwargs):
        super().__init__(container, *args, **kwargs)
        s.c = tk.Canvas(s, borderwidth=0, highlightthickness=0)
        s.scrollbar = tk.Scrollbar(s, orient='vertical', command=s.c.yview)
        s.scrollbar.pack(side='right', fill='y')
        s.c.configure(yscrollcommand=s.scrollbar.set)
        s.c.pack(side='left', fill='both', expand=True)
        s.frame = tk.Frame(s.c)
        s.frame.bind('<Configure>', lambda _: s.c.configure(scrollregion=s.c.bbox('all')))
        s.cWindow = s.c.create_window((0, 0), window=s.frame, anchor='nw')
        s.c.bind_all('<MouseWheel>', lambda e: s.c.yview_scroll(int(-1*e.delta/100), 'units'))





if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x300")

    scroll_frame = scrollFrame(root)
    scroll_frame.pack(fill="both", expand=True)

    # Add many widgets to demonstrate scrolling
    for i in range(50):
        tk.Label(scroll_frame.frame, text=f"Label {i+1}").grid(row=i, column=0, padx=10, pady=5)
        tk.Entry(scroll_frame.frame).grid(row=i, column=1, padx=10, pady=5)
    root.mainloop()