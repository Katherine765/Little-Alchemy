import cairosvg, os, random, pickle, requests, scrollFrame, tkinter as tk
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageTk

cW=850 ; sW=175 ; H=600 ; SS=70

# for file in os.listdir('assets'):
#     os.remove(f'assets\\{file}')

# what if something spawns on top of something that it combines with

with open('recipes.txt','rb') as f:
    recipes = pickle.load(f)
with open('items.txt') as f:
    items = [line.strip() for line in f.readlines()]
class Game:
    def __init__(s):
        s.tk = tk.Tk()
        s.tk.title('Little Alchemy')
        s.tk.configure(bg='#260026')
        s.tk.geometry(f'{sW+cW}x{H}')
        s.c = tk.Canvas(s.tk, width=cW, height=H, bg='#260026',highlightthickness=0)
        s.c.pack(side='left', fill="both", expand=True)
        s.scrollFrame = scrollFrame.scrollFrame(s.tk)
        s.scrollFrame.pack(side='right', fill="both", expand=True)
        
        #s.progText = s.c.create_text(0, H+20, anchor='sw', text='', font=('Microsoft JhengHei UI Light', 80), fill="#696969") 
        s.smallImgs = {} ; s.bigImgs = {} ; s.buttons = {} ; s.assetNames = []
        for name in set(['air','earth','fire','water']+[os.path.basename(f)[:-4] for f in os.listdir('assets')]):
            s.addAsset(name)
        s.cItems = {}
        s.draggingItem = None
        s.c.bind('<Button-1>', s.startDrag)
        s.c.bind('<ButtonRelease-1>', s.endDrag)
        s.tk.mainloop()

    def addAsset(s, name):
        if not f'{name}.png' in os.listdir('assets'):
            number = items.index(name) + 1
            url = f'https://hints.littlealchemy2.com/icons/{number}.svg'
            result = requests.get(url)
            with open(f'assets\\{name}.svg', 'wb') as f:
                for chunk in result.iter_content(100000):
                    f.write(chunk)
            cairosvg.svg2png(url=f'assets\\{name}.svg', write_to=f'assets\\{name}.png', background_color=None)
            os.remove(f'assets\\{name}.svg')
        s.assetNames.append(name)
        s.assetNames = sorted(s.assetNames)
        index = s.assetNames.index(name)
        img = Image.open(f'assets\\{name}.png')
        s.smallImgs[name] = ImageTk.PhotoImage(img.resize((30, 30)))
        s.bigImgs[name] = ImageTk.PhotoImage(img.resize((SS, SS)))
        s.buttons[name] = tk.Button(s.scrollFrame.frame, image=s.smallImgs[name],text=f'  {name}', compound='left', relief='flat', overrelief='flat', command=lambda:s.insertAsset(name), font=('Helvetica', 12,'bold'), bg='#380028', activebackground='#380028',fg='#ae753f',activeforeground='#ae753f')
        if index==len(s.assetNames)-1:
            s.buttons[name].pack(anchor='nw')
        else:
            s.buttons[name].pack(before=s.buttons[s.assetNames[index+1]],anchor='nw')
        #s.c.itemconfig(s.progText, text=f'{len(s.assetNames)}/579')

    def insertAsset(s, name, coord=None):
        if coord:
            x,y=coord
        else:
            x = random.randint(0, cW-SS)+SS/2
            y = random.randint(0, H-SS)+SS/2
        s.cItems[s.c.create_image(x,y, image=s.bigImgs[name])] = name
    
    def startDrag(s, e):
        # circular hitbox w/ radius SS/3, radius would normally be /2 but lets make it a little smaller
        for item in s.cItems:
            x,y = s.c.coords(item)
            if (x-e.x)**2+(y-e.y)*2 < (SS/3)**2:
                s.draggingItem = item
                s.c.bind('<Motion>', s.moveItem)
    def endDrag(s, e):
        if not s.draggingItem:
            return
        s.c.unbind('<Motion>')
        for item in s.cItems:
            if item==s.draggingItem:
                continue
            x,y = s.c.coords(item)
            if (x-e.x)**2+(y-e.y)*2 < (SS/2)**2:
                recipe = tuple(sorted([s.cItems[s.draggingItem],s.cItems[item]]))
                if recipe in recipes:
                    assetName = recipes[recipe]
                    if not assetName in s.assetNames:
                        s.addAsset(assetName)
                    x = max(SS/2, min(e.x, cW-SS/2))
                    y = max(SS/2, min(e.y, H-SS/2))
                    s.insertAsset(assetName, (x,y))
                    s.c.delete(s.draggingItem)
                    s.c.delete(item)
                    del s.cItems[s.draggingItem]
                    del s.cItems[item]
                    return
        if max(SS/2, min(e.x, cW-SS/2)) == cW-SS/2:
            s.c.delete(s.draggingItem)
            del s.cItems[s.draggingItem]
        s.draggingItem = None
    def moveItem(s, e):
        x = max(SS/2, min(e.x, cW-SS/2))
        y = max(SS/2, min(e.y, H-SS/2))
        s.c.coords(s.draggingItem, x, y)


g = Game()