# Qo'rg'on

**Dehqonlar yurti ozodlik yo'lida.** Movarounnahr shaharlari haqidagi, brauzerda ishlaydigan strategiya o'yini.

### [▶ O'yinni brauzerda o'ynash](https://tadqiqotchilar.github.io/Qorgon/)

### [📱 Android uchun APK yuklab olish](https://github.com/tadqiqotchilar/Qorgon/releases/latest)

### [🍏 iPhone'ga o'rnatish](#telefonda-iphone)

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

## Telefonda (Android)

```bash
bash tools/apk.sh
```

Buyruq `apk/Qorgon-<versiya>.apk` faylini yig'adi. Kerak bo'ladi: Android Studio va SDK 36. O'yin Android 8.0 va undan yangi telefonlarda, internetsiz ishlaydi. Yangi versiya chiqarishdan oldin `package.json` dagi `version` ni oshiring.

APK ni imzolovchi kalit birinchi yig'ishda `~/.android/qorgon/` papkasida yaratiladi. U yo'qolsa, telefonlardagi o'yinni yangilab bo'lmaydi, shuning uchun nusxasini saqlab qo'ying.

## Telefonda (iPhone)

O'yin App Store'da yo'q, u Safari orqali o'rnatiladi:

1. [O'yin sahifasini](https://tadqiqotchilar.github.io/Qorgon/) Safari'da oching. Havola Telegram ichida ochilgan bo'lsa, avval Safari'ga o'ting.
2. **Ulashish** belgisini bosing. U ko'rinmasa, avval **•••** ni bosing.
3. **«На экран Домой»** (Add to Home Screen) ni tanlang va bosh ekrandagi belgidan kiring.

Birinchi ochilganda 55 MB atrofida yuklanadi, shundan keyin o'yin to'liq ekranda va internetsiz ishlaydi. iOS 16 yoki undan yangisi tavsiya etiladi. O'rnatilgan nusxa Safari varag'idagidan alohida saqlanadi.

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
- `android/`: telefon uchun qobiq (bitta Activity va WebView), sinovi `tools/t_apk.mjs`, ikonkasi `tools/ikonka.py`.
- `tools/sw.js`: bosh ekrandagi nusxaning internetsiz ishlashi, fayllar ro'yxatini `vite.config.ts` qo'yadi. Sinovi `tools/t_ios.mjs`.
- `tools/t_*.js`: Playwright sinovlari. Ulardagi yo'llar muallif kompyuteriga moslangan.

## Musiqa va ovozlar

Musiqani simfonik orkestr ijro etgan: Borodin, Grig, Chaykovskiy va Rimskiy-Korsakov asarlari, Musopen to'plamidan (public domain). Karnay 2019-yilda Toshkentda yozib olingan. Ovoz effektlari CC0 litsenziyasidagi haqiqiy yozuvlar. To'liq ro'yxat: [MANBALAR.txt](public/assets/ovoz/MANBALAR.txt).

## Litsenziya

Kod [PolyForm Noncommercial 1.0.0](LICENSE), rasmlar [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.uz) litsenziyasida. Shaxsiy, o'quv va boshqa notijorat maqsadlarda foydalanish, o'zgartirish va tarqatish mumkin, muallif ko'rsatilsin. **Tijoriy foydalanish uchun muallifning alohida ruxsati kerak.** Musiqa public domain, ovoz effektlari CC0. Kutubxona va shriftlar o'z litsenziyasida qoladi, batafsil: [LITSENZIYALAR.md](public/assets/litsenziya/LITSENZIYALAR.md).
