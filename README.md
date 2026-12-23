# Qo'rg'on

**Dehqonlar yurti ozodlik yo'lida.** Movarounnahr shaharlari haqidagi, brauzerda ishlaydigan strategiya o'yini.

### [▶ O'yinni brauzerda o'ynash](https://tadqiqotchilar.github.io/Qorgon/)

![Shahar](docs/shahar.jpg)

Shahringizni quring, Arkni ko'taring, dehqonlardan askar tayyorlang va o'n to'rt shaharni birma-bir ozod qiling. Vaqti-vaqti bilan dushman ham sizning devorlaringizga bosqin qiladi.

![Yurish](docs/jang.jpg)

## Ishga tushirish

[Node.js](https://nodejs.org) 22.12 yoki undan yangi versiyasi kerak.

**Windows:** `Oyinni-boshlash.bat` faylini ikki marta bosing. Birinchi safar kerakli kutubxonalarni o'zi o'rnatadi.

**Boshqa tizimlar:**

```bash
npm install
npm run build
npm run play
```

O'yin http://localhost:5181 manzilida ochiladi va brauzer xotirasida saqlanadi.

## Ishlab chiqish

| Buyruq | Vazifasi |
|---|---|
| `npm run dev` | 5180-portda ishlab chiqish serveri |
| `npm run build` | turlarni tekshirish va `dist/` ga yig'ish |
| `npm run balance` | o'yin muvozanatini hisoblash |
| `bash tools/pages.sh` | yig'ib, GitHub Pages'ga joylash |

- `src/`: o'yin kodi (TypeScript, PixiJS). Narx, vaqt va kuch ko'rsatkichlari `src/data.ts` da.
- `public/assets/`: tayyor rasm va ovozlar.
- `tools/blender/`: bino, askar va belgilar modellari. Ular Blender 5.2 da skript bilan yasaladi.
- `tools/ovoz.py`: ovozlarni asl yozuvlardan tayyorlaydi (Python, NumPy, ffmpeg).
- `tools/t_*.js`: Playwright sinovlari. Ulardagi yo'llar muallif kompyuteriga moslangan.

## Musiqa va ovozlar

Musiqani simfonik orkestr ijro etgan: Borodin, Grig, Chaykovskiy va Rimskiy-Korsakov asarlari, Musopen to'plamidan (public domain). Karnay 2019-yilda Toshkentda yozib olingan. Ovoz effektlari CC0 litsenziyasidagi haqiqiy yozuvlar. To'liq ro'yxat: [MANBALAR.txt](public/assets/ovoz/MANBALAR.txt).

## Litsenziya

Kod [PolyForm Noncommercial 1.0.0](LICENSE), rasmlar [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.uz) litsenziyasida. Shaxsiy, o'quv va boshqa notijorat maqsadlarda foydalanish, o'zgartirish va tarqatish mumkin, muallif ko'rsatilsin. **Tijoriy foydalanish uchun muallifning alohida ruxsati kerak.** Musiqa public domain, ovoz effektlari CC0. Kutubxona va shriftlar o'z litsenziyasida qoladi, batafsil: [LITSENZIYALAR.md](public/assets/litsenziya/LITSENZIYALAR.md).
