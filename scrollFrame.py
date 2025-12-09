import tkinter as tk

class scrollFrame(tk.Frame):
    def __init__(s, container, *args, **kwargs):
        super().__init__(container, *args, **kwargs)
        s.c = tk.Canvas(s, borderwidth=0, highlightthickness=0, bg='#380028')
        s.scrollbar = tk.Scrollbar(s, orient='vertical', command=s.c.yview)
        s.scrollbar.pack(side='right', fill='y')
        s.c.configure(yscrollcommand=s.scrollbar.set)
        s.c.pack(side='left', fill='both', expand=True)
        s.frame = tk.Frame(s.c, bg='#380028')
        s.frame.bind('<Configure>', lambda _: s.c.configure(scrollregion=s.c.bbox('all')))
        s.cWindow = s.c.create_window((0, 0), window=s.frame, anchor='nw')
        s.c.bind_all('<MouseWheel>', lambda e: s.c.yview_scroll(int(-1*e.delta/100), 'units'))