// O'yin ma'lumotlari: binolar, askarlar, yurish shaharlari, topshiriqlar
export const GRID = 40, MAXL = 6;
export type Res = 'oltin' | 'don' | 'lal';
export type BId = 'ark' | 'dala' | 'bozor' | 'ombor' | 'xazina' | 'usta' | 'sarboz' | 'otov' | 'madrasa' | 'burj' | 'top' | 'manjaniq' | 'devor'
  | 'chinor' | 'meva' | 'archa' | 'terak' | 'hovuz' | 'gulzor' | 'bayroq' | 'tosh' | 'buta';
export type UId = 'dehqon' | 'nayza' | 'kamon' | 'sipoh' | 'pahlavon' | 'arava' | 'otliq' | 'tabib';
export interface BDef { name: string; desc: string; n: number; cat: 'iqtisod' | 'harbiy' | 'mudofaa' | 'bezak' | 'tosiq'; res: Res; cost: number[]; time: number[]; hp: number[]; count: number[]; ob?: number }
const S = 1, MIN = 60, H = 3600;
const T1 = [8 * S, 25 * S, 90 * S, 5 * MIN, 15 * MIN, 40 * MIN], T2 = [15 * S, 60 * S, 4 * MIN, 12 * MIN, 30 * MIN, H];
const c = (b: number, k = [1, 2.6, 7, 18, 40, 85]) => k.map(x => Math.round(b * x / 10) * 10);
const h = (b: number) => [1, 1.4, 2, 2.9, 4.1, 5.8].map(x => Math.round(b * x));
const deco = (name: string, desc: string, n: number, cost: number, ob: number, res: Res = 'oltin'): BDef => ({ name, desc, n, cat: 'bezak', res, cost: [cost], time: [0], hp: [1], count: [6, 8, 10, 12, 14, 16], ob });
export const B: Record<BId, BDef> = {
  ark: { name: 'Ark', desc: "Shahringizning yuragi. Arkni ko'tarsangiz, yangi binolar va darajalar ochiladi.", n: 5, cat: 'iqtisod', res: 'oltin', cost: [0, 1500, 6000, 20000, 60000, 150000], time: [0, 30, 3 * MIN, 12 * MIN, 35 * MIN, 80 * MIN], hp: [1300, 2000, 3000, 4500, 6500, 9500], count: [1, 1, 1, 1, 1, 1] },
  dala: { name: "Bug'doyzor", desc: "Dehqonlar bug'doy yetishtiradi. Don qo'shin yig'ish uchun kerak.", n: 3, cat: 'iqtisod', res: 'oltin', cost: c(150), time: T1, hp: h(320), count: [2, 3, 4, 5, 6, 7] },
  bozor: { name: 'Bozor', desc: "Karvonlar savdo qiladi va oltin olib keladi.", n: 3, cat: 'iqtisod', res: 'don', cost: c(150), time: T1, hp: h(340), count: [1, 2, 3, 4, 5, 6] },
  ombor: { name: 'Don ombori', desc: "Ko'proq don saqlash imkonini beradi.", n: 3, cat: 'iqtisod', res: 'oltin', cost: c(300), time: T1, hp: h(500), count: [1, 1, 2, 2, 3, 3] },
  xazina: { name: 'Xazina', desc: "Ko'proq oltin saqlash imkonini beradi.", n: 3, cat: 'iqtisod', res: 'don', cost: c(300), time: T1, hp: h(500), count: [1, 1, 2, 2, 3, 3] },
  usta: { name: 'Ustaxona', desc: "Har bir ustaxona bitta usta beradi. Usta ko'p bo'lsa, bir vaqtda ko'proq bino quriladi.", n: 2, cat: 'iqtisod', res: 'oltin', cost: [800, 2000, 5000, 12000, 30000, 60000], time: T1, hp: h(250), count: [2, 3, 3, 4, 4, 5] },
  sarboz: { name: 'Sarbozxona', desc: "Dehqonlardan askar tayyorlanadi. Darajasi oshsa, yangi askarlar ochiladi.", n: 3, cat: 'harbiy', res: 'oltin', cost: c(250), time: T2, hp: h(480), count: [1, 1, 2, 2, 2, 3] },
  otov: { name: "O'tovlar", desc: "Qo'shin qarorgohi. Askarlar shu yerda yashaydi va shaharni qo'riqlaydi.", n: 4, cat: 'harbiy', res: 'don', cost: c(250), time: T1, hp: h(400), count: [1, 2, 2, 3, 3, 4] },
  madrasa: { name: 'Madrasa', desc: "Olimlar harbiy ilmni rivojlantiradi: askarlarning kuchi va sog'lig'i oshadi.", n: 4, cat: 'harbiy', res: 'oltin', cost: c(900), time: T2, hp: h(600), count: [0, 1, 1, 1, 1, 1] },
  burj: { name: 'Kamon burji', desc: "Kamonchilar uzoqdagi dushmanni bittalab uradi.", n: 2, cat: 'mudofaa', res: 'oltin', cost: c(300), time: T2, hp: h(520), count: [1, 2, 3, 4, 5, 6] },
  top: { name: "To'p", desc: "Og'ir to'p o'qi atrofdagi dushmanlarga ham zarar yetkazadi.", n: 2, cat: 'mudofaa', res: 'oltin', cost: c(500), time: T2, hp: h(620), count: [0, 1, 2, 3, 4, 5] },
  manjaniq: { name: 'Manjaniq', desc: "Juda uzoqqa ulkan tosh otadi. Yaqindagi dushmanni ura olmaydi.", n: 3, cat: 'mudofaa', res: 'oltin', cost: c(900), time: T2, hp: h(560), count: [0, 0, 1, 1, 2, 3] },
  devor: { name: 'Devor', desc: "Paxsa devor dushman yo'lini to'sadi.", n: 1, cat: 'mudofaa', res: 'don', cost: [20, 80, 300, 900, 2500, 6000], time: [0, 0, 0, 0, 0, 0], hp: [320, 560, 950, 1600, 2500, 3800], count: [30, 60, 90, 120, 150, 180] },
  chinor: deco('Chinor', "Yuz yillik chinor soyasida choyxona gurungi bo'ladi.", 2, 400, 3), meva: deco("O'rik daraxti", "Bahorda oppoq gullaydi, yozda shirin meva beradi.", 1, 150, 1), archa: deco('Archa', "Zomin tog'laridan keltirilgan archa.", 1, 150, 1),
  terak: deco('Terak', "Ariq bo'yida o'sadigan baland terak.", 1, 120, 1), hovuz: deco('Hovuz', "Favvorali hovuz shaharga salqinlik beradi.", 3, 1500, 8), gulzor: deco('Gulzor', 'Atirgul va rayhonlar.', 1, 200, 2), bayroq: deco('Bayroq', "Atlas bayrog'ingiz hilpirab tursin.", 1, 250, 2),
  tosh: { ...deco('Xarsang', "Yo'lni to'sib yotgan tosh. Tozalasangiz, la'l topilishi mumkin.", 1, 80, 0), cat: 'tosiq' }, buta: { ...deco('Buta', "Yovvoyi buta. Tozalasangiz, la'l topilishi mumkin.", 1, 50, 0, 'don'), cat: 'tosiq' },
};
export const MAIN = Object.keys(B).filter(k => !['bezak', 'tosiq'].includes(B[k as BId].cat)) as BId[];
export const PROD = [60, 100, 160, 240, 340, 460];           // daqiqasiga
export const PRODCAP = 25;                                   // daqiqa
export const STORE0 = 3000, STORE = [4000, 10000, 25000, 60000, 120000, 220000], CAMP = [20, 26, 34, 42, 52, 64];
export interface DefStat { range: number; min: number; cd: number; dmg: number[]; splash: number; proj: 'oq' | 'toplama' | 'tosh' }
export const DEF: Partial<Record<BId, DefStat>> = {
  burj: { range: 7.5, min: 0, cd: .8, dmg: [12, 17, 24, 33, 45, 60], splash: 0, proj: 'oq' },
  top: { range: 6.5, min: 0, cd: 1.8, dmg: [26, 36, 50, 70, 95, 130], splash: 1.1, proj: 'toplama' },
  manjaniq: { range: 11, min: 3, cd: 4.6, dmg: [55, 75, 105, 145, 200, 270], splash: 1.8, proj: 'tosh' },
  ark: { range: 6.5, min: 0, cd: 1, dmg: [10, 16, 24, 34, 46, 62], splash: 0, proj: 'oq' },
};
export interface UDef { name: string; role: string; desc: string; sp: number; time: number; cost: number; hp: number; dps: number; range: number; speed: number; pref: 'any' | 'def' | 'res' | 'wall' | 'heal'; need: number; cd: number }
export const U: Record<UId, UDef> = {
  dehqon: { name: 'Dehqon', role: "Xalq lashkari", desc: "Ketmon ko'targan jasur dehqon. Arzon va tez yig'iladi.", sp: 1, time: 3, cost: 20, hp: 60, dps: 10, range: .7, speed: 2.1, pref: 'any', need: 1, cd: .9 },
  nayza: { name: 'Nayzador', role: 'Yengil piyoda', desc: "Telpakli nayzador. Uzun nayzasi bilan devorni ham, dushmanni ham sanchadi.", sp: 1, time: 5, cost: 45, hp: 100, dps: 16, range: 1, speed: 1.9, pref: 'any', need: 1, cd: .9 },
  kamon: { name: 'Kamonchi', role: 'Uzoqdan otuvchi', desc: "Atlas chopon kiygan mergan. Devor ortidagi nishonni ham uradi.", sp: 1, time: 6, cost: 60, hp: 52, dps: 15, range: 4.4, speed: 1.9, pref: 'any', need: 2, cd: 1.1 },
  sipoh: { name: 'Sipohiy', role: "Og'ir piyoda", desc: "Sovut, qalqon va egri qilich. Qo'shinning tayanchi.", sp: 2, time: 10, cost: 130, hp: 330, dps: 32, range: .7, speed: 1.7, pref: 'any', need: 2, cd: .9 },
  pahlavon: { name: 'Pahlavon', role: 'Kurash ustasi', desc: "Bo'z bolalardan chiqqan polvon. Gurzisi bilan avval mudofaa inshootlarini yakson qiladi.", sp: 5, time: 22, cost: 420, hp: 1500, dps: 58, range: .8, speed: 1.35, pref: 'def', need: 3, cd: 1.2 },
  arava: { name: "Qo'chqor arava", role: 'Devor buzar', desc: "Ikki askar itaradigan qo'chqor boshli to'sin. Devorlarga olti barobar zarar yetkazadi.", sp: 4, time: 25, cost: 380, hp: 800, dps: 26, range: .9, speed: 1.3, pref: 'wall', need: 3, cd: 1.5 },
  otliq: { name: 'Chavandoz', role: 'Otliq qo\'shin', desc: "Shamoldek tez otliq. Avval bozor, dala va omborlarga hujum qiladi.", sp: 4, time: 20, cost: 380, hp: 560, dps: 66, range: 1, speed: 3.3, pref: 'res', need: 4, cd: .9 },
  tabib: { name: 'Tabib', role: 'Davolovchi', desc: "Giyohlar bilan yaradorlarni oyoqqa turg'azadi.", sp: 4, time: 25, cost: 450, hp: 300, dps: 55, range: 3.6, speed: 1.7, pref: 'heal', need: 5, cd: 1 },
};
export const UIDS = Object.keys(U) as UId[];
export const ULM = [1, 1.2, 1.45, 1.75, 2.1, 2.5];          // askar darajasi ko'paytirgichi
export const uCost = (u: UId, l: number) => Math.round(U[u].cost * [12, 32, 80, 170, 340][l - 1] / 10) * 10 + 400;
export const uTime = (l: number) => [40, 150, 480, 1200, 2700][l - 1];
export interface City { id: string; name: string; lon: number; lat: number; bek: string; g: 'vodiy' | 'sahro' | 'tog'; lv: number; pre: string; bekSays: string; post: string; tax: number }
export const CITIES: City[] = [
  { id: 'nurota', name: 'Nurota', lon: 65.69, lat: 40.56, bek: "To'raqul", g: 'tog', lv: 1, tax: 10, pre: "Nurota chashmasi yonidagi kichik qo'rg'onda soliqchi To'raqul o'tiribdi. O'tgan yili hosilimizning yarmini tortib olgan edi. Dehqonlarni yig', haqimizni qaytaramiz!", bekSays: "Ketmon ko'targan bir to'da dehqonmi? Qani, kelib ko'ringlar-chi!", post: "Nurota ozod! Chashma suvi yana dalalarga oqadi. Qo'shni qishloqlar ham bizga qo'shilmoqchi." },
  { id: 'gijduvon', name: "G'ijduvon", lon: 64.68, lat: 40.1, bek: 'Sherbek', g: 'vodiy', lv: 2, tax: 14, pre: "G'ijduvon kulollari sopol idishlarga to'langan boj tufayli xonavayron bo'ldi. Shahar burjini ehtiyot bo'lib chetlab o't.", bekSays: "Mening burjim qirg'iyning ko'zidan o'tkir. Bir qadam ham yaqinlashma!", post: "Kulollar senga ko'k koshinlar sovg'a qildi. Endi binolarimiz yanada go'zal bo'ladi." },
  { id: 'buxoro', name: 'Buxoro', lon: 64.42, lat: 39.77, bek: 'Mirzo Olim', g: 'sahro', lv: 3, tax: 20, pre: "Buxoro Arkining devorlari baland. Kamonchilar devor ortidan otadi, nayzadorlar esa yo'l ochadi. Shoshma, avval kuzat.", bekSays: "Bu devorlar ming yil turgan. Sen esa bir kun ham turolmaysan!", post: "Buxoro darvozalari ochildi! Karvonlar yana Ipak yo'liga chiqmoqda." },
  { id: 'qorakol', name: "Qorako'l", lon: 63.85, lat: 39.5, bek: "Bo'riboy", g: 'sahro', lv: 4, tax: 22, pre: "Cho'l chekkasidagi Qorako'lda Bo'riboyning otliqlari karvonlarni talaydi. Yo'lni tozalash kerak.", bekSays: "Cho'lda qonun yo'q. Bu yerda mening qilichim qonun!", post: "Karvon yo'li xavfsiz. Savdogarlar senga duo qilmoqda." },
  { id: 'xiva', name: 'Xiva', lon: 60.36, lat: 41.38, bek: 'Avazxon', g: 'sahro', lv: 5, tax: 28, pre: "Qizilqumni kesib, Xivaga yetdik. Ichan qal'aning ichida to'plar bor. To'p o'qi to'dani birdan uradi, askarlarni yoyib tushir.", bekSays: "Qumdan o'tib kelibsan, qumda qolasan!", post: "Xorazm lazgisi butun kecha tinmadi! Xiva ustalari sening Arkingga o'yma eshik yasadi." },
  { id: 'urganch', name: "Ko'hna Urganch", lon: 59.15, lat: 42.33, bek: 'Temirqul', g: 'vodiy', lv: 6, tax: 30, pre: "Amudaryo etagidagi qadimiy Urganch. Temirqul devorlarni ikki qavat qilgan. Qo'chqor aravalar shu yerda asqotadi.", bekSays: "Birinchi devorni yiqitsang, ikkinchisi kutib turibdi!", post: "Daryo bo'yidagi yerlar yana dehqonlarniki." },
  { id: 'qarshi', name: 'Qarshi', lon: 65.79, lat: 38.86, bek: "Do'stmurod", g: 'sahro', lv: 7, tax: 34, pre: "Qarshi dashtida don omborlari to'la. Uni olsak, qo'shin butun qish to'q bo'ladi.", bekSays: "Bir hovuch ham don bermayman!", post: "Omborlar ochildi, har bir xonadonga bug'doy tarqatildi." },
  { id: 'shahrisabz', name: 'Shahrisabz', lon: 66.83, lat: 39.05, bek: 'Oqsaroy sohibi Ulug\'nazar', g: 'tog', lv: 8, tax: 38, pre: "Oqsaroy peshtog'i uzoqdan ko'rinadi. \"Qudratimizga shubha qilsang, binolarimizga boq\" deb yozilgan. Biz shubha qilamiz!", bekSays: "Oqsaroyning soyasi ham senga og'irlik qiladi!", post: "Shahrisabz bizniki! Pahlavonlar maydonda kurash tushmoqda." },
  { id: 'termiz', name: 'Termiz', lon: 67.28, lat: 37.22, bek: 'Boysunqur', g: 'sahro', lv: 9, tax: 42, pre: "Janubiy darvoza Termiz. Manjaniqlar uzoqqa otadi, lekin yaqinidagini ura olmaydi. Otliqlarni tez yetkaz.", bekSays: "Toshlarim daryoning narigi qirg'og'iga yetadi!", post: "Janub chegarasi mustahkam. Endi shimolga yuramiz." },
  { id: 'jizzax', name: 'Jizzax', lon: 67.84, lat: 40.12, bek: "Ilono'tdi Qo'shbegi", g: 'tog', lv: 10, tax: 46, pre: "Ilono'tdi darasi tor. Kim uni egallasa, sharq yo'li uniki. Tabiblarni pahlavonlar ortidan yubor.", bekSays: "Bu daradan ilon ham mening iznimsiz o'tmaydi!", post: "Dara ochiq! Toshkentga yo'l ko'rindi." },
  { id: 'toshkent', name: 'Toshkent', lon: 69.24, lat: 41.3, bek: 'Yunusbek', g: 'vodiy', lv: 11, tax: 52, pre: "O'n ikki darvozali Toshkent. Yunusbek dono odam, lekin Qora Bekdan qo'rqadi. Kuchimizni ko'rsatsak, o'zi ham biz tomonga o'tadi.", bekSays: "Meni yengsang, senga ergashaman. Qani, ko'raylik!", post: "Yunusbek so'zida turdi: Toshkent ustalari biz bilan!" },
  { id: 'qoqon', name: "Qo'qon", lon: 70.94, lat: 40.53, bek: 'Xudoyor', g: 'vodiy', lv: 12, tax: 58, pre: "Farg'ona vodiysining boy shahri. O'rda atrofida burjlar zich joylashgan.", bekSays: "O'rdamning yetti darvozasi bor, yettisi ham senga yopiq!", post: "Vodiy bog'lari gulladi. Qo'qon hunarmandlari qurol-aslaha yuboryapti." },
  { id: 'andijon', name: 'Andijon', lon: 72.34, lat: 40.78, bek: "Shohruh mirzo", g: 'tog', lv: 13, tax: 64, pre: "Sharqdagi oxirgi qal'a. Bu yerni olsak, Samarqand yolg'iz qoladi.", bekSays: "Qora Bekning eng sodiq qilichi menman!", post: "Butun vodiy birlashdi. Endi faqat Samarqand qoldi." },
  { id: 'samarqand', name: 'Samarqand', lon: 66.96, lat: 39.65, bek: 'Qora Bek', g: 'vodiy', lv: 14, tax: 100, pre: "Mana, Samarqand! Qora Bek shu taxtda o'tirib elni xonavayron qildi. Karmana dalalaridan boshlangan yo'l shu yerda tugaydi. Olg'a!", bekSays: "Dehqon bolasi taxtga da'vogar bo'libdi-da? Kel, seni kutyapman!", post: "Qora Bek qochdi! Karnay-surnay yangradi, el birlashdi. Taxtga sen o'tirmading, balki elni o'tirg'izding. Bu yurt endi mehnatkash xalqniki!" },
];
export interface Quest { id: string; t: string; hint: string; oltin?: number; don?: number; lal?: number }
export const QUESTS: Quest[] = [
  { id: 'b:dala:2', t: "Ikkinchi bug'doyzorni quring", hint: "Pastdagi «Qurish» tugmasini bosing va Bug'doyzorni tanlang.", oltin: 200, lal: 3 },
  { id: 'b:bozor:1', t: 'Bozor quring', hint: "Bozor oltin keltiradi. «Qurish» → «Xo'jalik».", oltin: 200, lal: 3 },
  { id: 'c:500', t: "500 birlik hosil yig'ing", hint: "Dala yoki bozor ustida belgi chiqsa, uni bosing.", don: 300, lal: 3 },
  { id: 'b:otov:1', t: "O'tovlar o'rnating", hint: "Askarlar yashashi uchun joy kerak.", don: 300, lal: 3 },
  { id: 'b:sarboz:1', t: 'Sarbozxona quring', hint: "Shu yerda dehqonlar askarga aylanadi.", don: 400, lal: 5 },
  { id: 't:12', t: '12 ta askar tayyorlang', hint: "Sarbozxonani bosib, «Askar yig'ish»ni tanlang.", don: 400, lal: 5 },
  { id: 'w:1', t: 'Nurotani ozod qiling', hint: "Chap pastdagi «Yurish» xaritasini oching.", oltin: 800, don: 800, lal: 10 },
  { id: 'b:burj:1', t: 'Kamon burji quring', hint: "Dushman ham qarab turmaydi. Mudofaani mustahkamlang.", oltin: 300, lal: 5 },
  { id: 'l:ark:2', t: 'Arkni 2-darajaga ko\'taring', hint: "Arkni bosing va «Oshirish»ni tanlang.", oltin: 600, don: 600, lal: 15 },
  { id: 'b:devor:20', t: "20 ta devor qo'ying", hint: "Devorlarni burj va ombor atrofiga qo'ying.", don: 500, lal: 5 },
  { id: 'l:sarboz:2', t: 'Sarbozxonani 2-darajaga oshiring', hint: "Kamonchi va Sipohiy ochiladi.", don: 800, lal: 8 },
  { id: 'w:2', t: "G'ijduvonni ozod qiling", hint: "Kamonchilar yordam beradi.", oltin: 1200, don: 1200, lal: 10 },
  { id: 'r:1', t: "Bitta bosqinni qaytaring", hint: "Chapdagi «Bosqin» belgisi chiqqanda uni bosing.", oltin: 1000, don: 1000, lal: 10 },
  { id: 'b:madrasa:1', t: 'Madrasa quring', hint: "Askarlarni kuchaytirish uchun ilm kerak.", oltin: 1200, lal: 10 },
  { id: 'u:1', t: "Madrasada bitta askar turini oshiring", hint: "Madrasani bosing → «Ilm».", don: 1500, lal: 10 },
  { id: 'w:3', t: 'Buxoroni ozod qiling', hint: "Avval qo'shinni to'ldiring.", oltin: 2500, don: 2500, lal: 15 },
  { id: 'l:ark:3', t: "Arkni 3-darajaga ko'taring", hint: "3-daraja Ark ko'k gumbazli bo'ladi!", oltin: 3000, don: 3000, lal: 25 },
  { id: 'o:20', t: "Obodlikni 20 ga yetkazing", hint: "Hovuz, chinor, gulzor kabi bezaklar qo'ying.", oltin: 2000, lal: 10 },
  { id: 'w:5', t: 'Xivani ozod qiling', hint: "Qorako'ldan keyin Xiva keladi.", oltin: 5000, don: 5000, lal: 20 },
  { id: 'l:ark:4', t: "Arkni 4-darajaga ko'taring", hint: '', oltin: 9000, don: 9000, lal: 30 },
  { id: 'w:8', t: 'Shahrisabzni ozod qiling', hint: '', oltin: 15000, don: 15000, lal: 30 },
  { id: 'l:ark:5', t: "Arkni 5-darajaga ko'taring", hint: "Marmar va oltin zamoni.", oltin: 25000, don: 25000, lal: 40 },
  { id: 'w:11', t: 'Toshkentni ozod qiling', hint: '', oltin: 40000, don: 40000, lal: 50 },
  { id: 'w:14', t: 'Samarqandni ozod qiling va yurtni birlashtiring', hint: "Bu so'nggi jang!", oltin: 100000, don: 100000, lal: 200 },
];
