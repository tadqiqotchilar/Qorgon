"""Android va iPhone (bosh ekran) ikonkasi: ko'k fon va o'yindagi sipoh. Ishga tushirish: python tools/ikonka.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parent.parent; OUT = R / 'android/app/src/main/res/drawable-nodpi'; N = 432  # 108dp, xxxhdpi
rd = lambda n: Image.open(R / f'public/assets/{n}.webp').convert('RGBA')

# fon: ko'k doira nur va ortda oltin naqshli qalqon
fon = Image.new('RGBA', (N, N), '#12305e'); nur = Image.new('RGBA', (N, N)); ImageDraw.Draw(nur).ellipse((36, 16, N - 36, N - 56), fill='#2f7fd0')
fon.alpha_composite(nur.filter(ImageFilter.GaussianBlur(48))); q = rd('i_qalqon').resize((238, 238), Image.LANCZOS); fon.alpha_composite(q, ((N - 238) // 2, 92)); fon.convert('RGB').save(OUT / 'ikonka_fon.webp', quality=92)

# old: sipohning beligacha bo'lgan qismi, ko'rinadigan 288 px doiraga sig'adi
s = rd('p_sipoh_blue_4'); s = s.crop(s.getbbox()); k = 1.32; s = s.resize((round(s.width * k), round(s.height * k)), Image.LANCZOS)
old = Image.new('RGBA', (N, N)); x, y = (N - s.width) // 2, 88; soya = Image.new('RGBA', (N, N)); soya.paste((8, 18, 40, 170), (x, y + 8), s); old.alpha_composite(soya.filter(ImageFilter.GaussianBlur(9))); old.alpha_composite(s, (x, y)); old.save(OUT / 'ikonka_old.webp', quality=92)

# ko'rib chiqish uchun
im = Image.alpha_composite(fon, old).crop((72, 72, 360, 360)); m = Image.new('L', (288, 288)); ImageDraw.Draw(m).ellipse((0, 0, 287, 287), fill=255); w = Image.new('RGB', (600, 300), 'white'); w.paste(im.convert('RGB'), (6, 6), m); w.paste(im.convert('RGB').resize((72, 72), Image.LANCZOS), (340, 110), m.resize((72, 72))); w.save(R / 'tools/out/ikonka.png')

# bosh ekran ikonkasi: iOS burchaklarni o'zi yumaloqlaydi, shu sabab to'liq kvadrat va shaffofsiz
kv = Image.alpha_composite(fon, old).crop((60, 60, 372, 372)).convert('RGB')
for n in (180, 192, 512): kv.resize((n, n), Image.LANCZOS).save(R / f'public/assets/ilova_{n}.png', optimize=True)
