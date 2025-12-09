import bs4, pickle, requests

# create items file
items = []
for i in range(0, 623):
    if i==117:
        items.append('frankenstein\'s-monster')
        continue
    elif i==134:
        items.append('double rainbow!')
        continue
    url = f'https://hints.littlealchemy2.com/icons/{i}.svg'
    result = requests.get(url)
    try:
        result.raise_for_status()
        soup = bs4.BeautifulSoup(result.text)
        items.append('-'.join(soup.select('title')[0].text.split(' ')))
    except:
        items.append('')
with open('items.txt','w') as f:
    f.write('\n'.join(items))

# create recipes file
recipes = {}
for item in items:
    if not item:
        continue
    url = f'https://hints.littlealchemy2.com/item/{item}'
    result = requests.get(url)
    result.raise_for_status()
    soup = bs4.BeautifulSoup(result.text)
    ingredients = [element.text for element in soup.select('span.item-name')]
    while ingredients:
        recipes[tuple(sorted([ingredients.pop(),ingredients.pop()]))] = item
with open('recipes.txt','wb') as f:
    pickle.dump(recipes,f)