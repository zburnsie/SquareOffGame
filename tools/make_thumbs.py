#!/usr/bin/env python3
"""Rebuild photos/thumbs.json, the example picture on each tile of the category picker.
Add a line to PICKS to choose the example for a category; otherwise its first photo is used.
Run from the repo root: python3 tools/make_thumbs.py   (needs Pillow)"""
import base64, io, json
from PIL import Image, ImageFilter

PICKS = {  # category id: the answer whose photo is the example
 'ph-actors':'Ryan Reynolds','ph-animals':'Panda','ph-disney-characters':'Pumbaa','ph-famous-athletes':'Simone Biles',
 'ph-fruits-and-vegetables':'Watermelon','ph-kitchen-items':'Toaster','ph-logos':'Shell','ph-ocean-animals':'Octopus',
 'ph-pro-sports-logos':'Jacksonville','ph-famous-dishes':'Spaghetti','ph-harry-potter-characters':'Rubeus Hagrid',
 'ph-arts-and-crafts':'Crochet','ph-toys':'Yo-yo','ph-landmarks':'Colosseum','ph-pokemon':'Snorlax','ph-makeup':'Makeup brush',
 'ph-cereal':'Apple Jacks','ph-minecraft':'Zombie','ph-general-science':'DNA','ph-pop-stars':'Rihanna','ph-nba-players':'LeBron',
 'ph-nfl-players':'Julio Jones','ph-gilmore-girls-characters':'Lorelai','ph-mcu-characters':'Deadpool','ph-movie-posters':'Finding Nemo',
 'ph-christmas-movies':'Home Alone','ph-cartoon-characters':'Snoopy','ph-dog-breeds':'Corgi','ph-commercial-mascots':'Froot Loops',
 'ph-human-anatomy':'Rib cage','ph-musical-instruments':'French horn','ph-flowers':'Lotus','ph-ballroom-dance':'Viennese',
 'ph-bluey':'Bluey','ph-argentina':'Diego Marad','ph-mario-characters':'Yoshi','ph-office-supplies':'Stapler','ph-villains':'Darth Maul',
 'ph-album-covers':'The Velvet','ph-candy-and-snacks':'Gummy bears','ph-sitcom-characters':'Dwight','ph-skylines':'New York',
 'ph-holidays':'Hanukkah','ph-outer-space':'Saturn','ph-sports-equipment':'Tennis racket','ph-disneyland':'Sleeping Beauty',
 'ph-school-supplies':'Pencils','ph-christmas-decorations':'Gingerbread','ph-famous-wars':'Revolutionary War (Washington',
}
EXTRA = {'candy': ('ph-candy-and-snacks', 'Skittles')}  # categories that borrow another one's photos
W, H = 340, 190

def thumb(uri):
    im = Image.open(io.BytesIO(base64.b64decode(uri.split(',', 1)[1]))).convert('RGB')
    w, h = im.size
    px = [im.getpixel(p) for p in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3))]
    flat = all(max(abs(a - b) for a, b in zip(px[0], q)) < 14 for q in px)
    if flat or w / h < 1.15:      # cut-outs, logos, squares, tall photos: show all of it
        bg = Image.new('RGB', (W, H), px[0]) if flat else im.resize((W, H)).filter(ImageFilter.GaussianBlur(18))
        im.thumbnail((W - 16, H - 16) if flat else (W, H), Image.LANCZOS)
        if im.width < W - 16 and im.height < H - 16:
            s = min((W - 16) / im.width, (H - 16) / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        bg.paste(im, ((W - im.width) // 2, (H - im.height) // 2)); out = bg
    else:                                # wide photos: fill the tile
        s = max(W / w, H / h); im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
        x, y = (im.width - W) // 2, (im.height - H) // 2; out = im.crop((x, y, x + W, y + H))
    b = io.BytesIO(); out.save(b, 'JPEG', quality=78)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

idx = {c['id']: c for c in json.load(open('photos/index.json')) if c.get('kind') != 'audio'}
out = {}
def one(key, cid, want):
    a = idx[cid]['answers']
    i = next((k for k, x in enumerate(a) if want and x.lower().startswith(want.lower())), None)
    if want and i is None: print('no match:', cid, want)
    out[key] = thumb(json.load(open(f'photos/{cid}.json'))[i or 0])
for cid in idx: one(cid, cid, PICKS.get(cid))
for key, (cid, want) in EXTRA.items(): one(key, cid, want)
json.dump(out, open('photos/thumbs.json', 'w'), separators=(',', ':'))
print(len(out), 'examples,', sum(map(len, out.values())) // 1024, 'KB')
