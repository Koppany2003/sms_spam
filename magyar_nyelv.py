import random
from pathlib import Path

random.seed(42)
dataset_path = Path("data/SMSSpamCollection")

spam_sablonok = [
    "Üdv! Nyert egy vadonatúj {termek} készüléket! Kattintson ide az átvételhez: {link}",
    "GRATULÁLUNK! Ön nyert egy {termek} nyereményt! Igényelje most itt: {link}",
    "Üdv! Nyert egy {termek}-et, vegye át a nyereményét még ma: {link}",
    "SÜRGŐS ÉRTESÍTÉS: A csomagja kézbesítése felfüggesztve vámkezelés miatt. Fizesse be a {osszeg} Ft díjat: {link}",
    "BIZTONSÁGI RIASZTÁS: Bankszámláját ideiglenesen zároltuk szokatlan belépés miatt. Azonosítsa magát: {link}",
    "INGYEN {osszeg} Ft bónusz várja! Nincs befizetési kötelezettség, játsszon most: {link}",
    "Utolsó esély! Ma éjfélig {szazalek}% kedvezmény minden {termek} termékre! Rendelje meg itt: {link}",
    "Kedves Ügyfelünk! Adóvisszatérítésre jogosult ({osszeg} Ft). Adja meg kártyaadatait a kiutaláshoz: {link}",
    "Keress napi {osszeg} Ft-ot otthonról, tapasztalat nélkül! Csatlakozz csapatunkhoz: {link}",
    "FIGYELEM! Befizetetlen számlája van, amely végrehajtás alá kerül 24 órán belül: {link}",
    "A Magyar Posta értesíti: csomagja címhiány miatt nem kézbesíthető. Frissítse adatait: {link}",
    "SZUPER AKCIÓ! Vásárolj 1-et, 3-at kapsz ajándékba! Limitált készlet, kattints ide: {link}",
    "Ingyenes hitel előminősítés 5 perc alatt, BAR-listásoknak is! Igényelje most: {link}",
    "Nyertél egy {osszeg} Ft-os vásárlási utalványt! Kattints a linkre az aktiváláshoz: {link}",
    "Kriptovaluta befektetés garantált {szazalek}%-os hozammal 7 nap alatt! Regisztrálj ingyen: {link}",
]

ham_sablonok = [
    "Szia! Mikor találkozunk holnap az egyetem előtt? A {ido}-es előadás előtt jó lenne átnézni a jegyzeteket.",
    "Köszi a tegnapi segítséget a Python kóddal, végre lefutott hiba nélkül a modell!",
    "Bevásárlólista: tej, kenyér, sajt, paradicsom, csirkemell. Be tudsz ugrani a boltba hazafelé?",
    "Emlékeztető: holnap {ido}-kor fogorvosi időpontod van a belvárosi rendelőben.",
    "Szia Anya, szerencsésen megérkeztem Budapestre, a vonat csak {perc} percet késett. Este hívlak!",
    "A pénteki projektmegbeszélést áttettük {ido}-ra a {terem}-es terembe. Kérlek jelezz vissza, ha jó!",
    "Megkaptam az e-mailt a csatolt PDF-fel, délután átnézem és küldöm a javításokat.",
    "Boldog születésnapot kívánok! Remélem szuper napod lesz, hétvégén megünnepeljük!",
    "Szia, sajnos ma kicsit később érek oda a kávézóba, kb. {ido} körül ott vagyok.",
    "A rendelésed (#{rendeles}) összekészítés alatt áll. Hamarosan értesítünk a futár érkezéséről.",
    "Holnap délelőtt ráérsz egy {perc} perces egyeztetésre a prezentáció diáiról?",
    "Gratulálok a sikeres vizsgához! Nagyon ügyes voltál, megérdemled a pihenést.",
    "Átküldtem a kész dokumentációt a közös mappába, nézd át kérlek, ha van egy kis időd.",
    "Milyen volt a mai edzés? Holnap délután {ido}-kor megyünk együtt futni?",
    "Ne felejtsd el elhozni a töltőt és a jegyzetfüzetet a holnapi gyakorlatra!",
]

termekek = ["iPhone 17", "iPhone 16 Pro", "Samsung Galaxy S25", "MacBook Air", "PlayStation 5", "okosóra", "tablet"]
linkek = [
    "http://nyeremeny.xyz",
    "http://bit.ly/atvetel-most",
    "http://csomag-ertesito.top/fizetes",
    "https://bank-azonositas.info/login",
    "http://ingyen-bonusz.net/start",
    "http://akcio-kupon.org/rendeles",
]
osszegek = ["1.990", "25.000", "50.000", "85.000", "150.000", "250.000", "500.000"]
szazalekok = ["70", "80", "85", "90", "200", "300"]
idopontok = ["8:30", "9:15", "10:00", "12:30", "14:00", "15:45", "17:30", "18:15"]

uj_sorok = set()

while len(uj_sorok) < 300:
    sablon = random.choice(spam_sablonok)
    szoveg = sablon.format(
        termek=random.choice(termekek),
        link=random.choice(linkek),
        osszeg=random.choice(osszegek),
        szazalek=random.choice(szazalekok),
    )
    if random.random() < 0.5:
        szoveg += f" Kód: VIP{random.randint(100, 999)}!"
    uj_sorok.add(("spam", szoveg))

while len(uj_sorok) < 600:
    sablon = random.choice(ham_sablonok)
    szoveg = sablon.format(
        ido=random.choice(idopontok),
        perc=random.randint(5, 25),
        terem=random.randint(101, 412),
        rendeles=random.randint(10000, 99999),
    )
    if random.random() < 0.5:
        szoveg += f" Üdv, {random.choice(['Bence', 'Anna', 'Gábor', 'Dóri', 'Máté', 'Eszter'])}!"
    uj_sorok.add(("ham", szoveg))

with dataset_path.open("a", encoding="utf-8", newline="\n") as f:
    f.write("\n")
    for label, msg in uj_sorok:
        f.write(f"{label}\t{msg}\n")

print(f"Kész! {len(uj_sorok)} egyedi magyar üzenet hozzáadva.")