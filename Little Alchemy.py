import copy, csv, os, pandas as pd, random, requests, scrollFrame, tkinter as tk
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageTk

cW=850 ; sW=150 ; H=500 ; SS=50

for file in os.listdir('assets'):
    os.remove(f'assets/{file}')

# this saves your progress and it is just one progress, clear assets folder to restart
# can repeatedly bind and unbind motion
# need a way to remove things from the screen
# yes it woulda been better to have the items drag off of the scrollbar but i only had so much time
# have to release two things touching to see if they combine
# what was the difference between bind and bind all again? bind is for a
# find the background
# number counter thing in corner

# use external sources to set up imgKey list and recipes dict
if not 'recipes.csv' in os.listdir():
    tables = pd.read_html('https://www.ign.com/wikis/little-alchemy/Little_Alchemy_Cheats_-_List_of_All_Combinations')
    tables[0].to_csv('recipes.csv', index=False, index_label=False)
with open('recipes.csv') as f:
    reader = csv.reader(f)
    next(reader)
    next(reader)
    recipes = {}
    for row in reader:
        ingredientss = [tuple(sorted(two.lower().split(', '))) for two in row[1].split(' / ')]
        for ingredients in ingredientss:
            recipes[ingredients] = row[0].lower()
del recipes[('available from start.',)]
with open('imgKey.txt') as f:
    imgKey = [line.strip() for line in f.readlines()]

class Game:
    def __init__(s):
        s.tk = tk.Tk()
        s.tk.title('Little Alchemy')
        s.tk.geometry(f'{sW+cW}x{H}')
        s.c = tk.Canvas(s.tk, width=cW, height=H, bg='#ece7df')
        s.c.pack(side='left')
        s.scrollFrame = scrollFrame.scrollFrame(s.tk)
        s.scrollFrame.pack(side='right', fill="both", expand=True)
        
        s.progText = s.c.create_text(0, H+20, anchor='sw', text='', font=('Microsoft JhengHei UI Light', 80), fill="#696969") 
        s.smallImgs = {} ; s.bigImgs = {} ; s.buttons = {} ; s.assetNames = []
        for name in set(['air','earth','fire','water']+[os.path.basename(f)[:-4] for f in os.listdir('assets')]):
            s.addAsset(name)
        s.cItems = {} # rectID : asset name
        s.draggingItem = None
        s.c.bind('<Button-1>', s.startDrag)
        s.c.bind('<ButtonRelease-1>', s.endDrag)
        s.tk.mainloop()

    def addAsset(s, name):
        dashName = '-'.join(name.split(' '))
        if not f'{dashName}.png' in os.listdir('assets'):
            number = imgKey.index(dashName)+1 # txt file imaging starts at 1
            url = f'https://littlealchemy.com/hints/icons-png/{number}.png'
            result = requests.get(url)
            with open(f'assets/{dashName}.png', 'wb') as f:
                for chunk in result.iter_content(100000):
                    f.write(chunk)
        s.assetNames.append(name)
        s.assetNames = sorted(s.assetNames)
        index = s.assetNames.index(name)
        s.smallImgs[name] = ImageTk.PhotoImage(Image.open(f'assets\\{name}.png').resize((20, 20)))
        s.bigImgs[name] = ImageTk.PhotoImage(Image.open(f'assets\\{name}.png').resize((SS, SS)))
        s.buttons[name] = tk.Button(s.scrollFrame.frame, image=s.smallImgs[name],text=f'  {name}', compound='left', relief='flat', overrelief='flat', command=lambda:s.insertAsset(name), font=('Helvetica', 10,'bold'))
        if index==len(s.assetNames)-1:
            s.buttons[name].pack(anchor='nw')
        else:
            s.buttons[name].pack(before=s.buttons[s.assetNames[index+1]],anchor='nw')
        s.c.itemconfig(s.progText, text=f'{len(s.assetNames)}/580')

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
        s.c.unbind('<Motion>')
        # check if the released image is intersecting another image
        # use e.x and e.y as the dragging item's coords
        for item in s.cItems:
            if item==s.draggingItem:
                continue
            x,y = s.c.coords(item)
            if (x-e.x)**2+(y-e.y)*2 < (SS/2)**2: # hopefully this hitbox is okay
                recipe = tuple(sorted([s.cItems[s.draggingItem],s.cItems[item]]))
                if recipe in recipes:
                    # good so far
                    assetName = recipes[recipe]
                    s.addAsset(assetName)
                    s.insertAsset(assetName, (e.x, e.y))
                    s.c.delete(s.draggingItem)
                    s.c.delete(item)
                    del s.cItems[s.draggingItem]
                    del s.cItems[item]
                    return



        s.draggingItem = None



    def moveItem(s, e):
        x = max(SS/2, min(e.x, cW-SS/2))
        y = max(SS/2, min(e.y, H-SS/2))
        s.c.coords(s.draggingItem, x, y)


g = Game()