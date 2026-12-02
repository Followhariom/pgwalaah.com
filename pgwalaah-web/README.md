# PG WALAAH Website – Kaise use karein

Ye folder poori website hai. `index.html` double-click karo to browser me khul jayegi.
Hosting par jaate waqt **is folder ke andar ki saari files/folders** upload karo (`index.html` sabse upar rehni chahiye).

---

## 1. Folder ka naksha

```
pgwalaah-website/
├── index.html            ← website (build.py banata hai, haath se edit mat karo)
├── README.md             ← ye file
├── robots.txt, sitemap.xml
├── data/
│   ├── pgs.json          ← har PG ki details (naam, price, address, map link, status)
│   └── gallery.json      ← gallery ke photo ke caption
├── images/
│   ├── site/             ← website ki common photos (hero, about, logo...)
│   ├── gallery/          ← Gallery section ki photos
│   └── properties/       ← HAR PG KA APNA ALAG FOLDER
│       ├── sector-59-plot-100/
│       ├── sector-59-plot-101/
│       ├── sector-63-d-418/
│       ├── sector-63-gali-7/
│       ├── sector-63-gali-10-girls/
│       ├── sector-66-m-96a/
│       ├── sector-70-bh-118/
│       └── ... (coming soon wale PGs ke folder bhi hain, abhi khaali)
└── tools/
    ├── build.py          ← index.html dobara banane ka tool
    └── template.html     ← website ka design
```

---

## 2. Photo badalne ke 4 SONE KE RULES

1. **File ka naam kabhi mat badlo.** Nayi photo ko wahi naam do jo purani ka tha (jaise `cover.jpg`) aur purani ko replace kar do.
2. **Har PG ke folder me uski apni photos hain.** Ek PG ki photo badalne se doosre PG par koi asar nahi padta, kyunki koi bhi photo do jagah share nahi hoti.
3. **Photo ka ratio sahi rakho** (neeche table). Ratio galat hone par photo beech se crop hogi, design kharab nahi hoga.
4. **Photo compress karke daalo** (size neeche table me). Bahut badi photo se site slow hoti hai.

> Abhi jo photos folders me hain wo **sample/temporary** hain (aapki di hui photos se). Isliye ho sakta hai kisi PG me kisi aur PG ki photo dikhe. Har folder me asli photos daalke replace kar do.

---

## 3. Har photo ka size (zaroor padho)

### A. Har PG ka folder  `images/properties/<pg-folder>/`

| File | Kahan dikhti hai | Ratio | Best size | Kam se kam | Max file size |
|---|---|---|---|---|---|
| `cover.jpg` | PG ke **card** par (card ki main photo) | **4:3** (landscape) | **1200 × 900 px** | 800 × 600 | 200 KB |
| `photo-1.jpg` … `photo-8.jpg` | "View property" kholne par **photo slider** | **4:3** (landscape) | **1200 × 900 px** | 800 × 600 | 250 KB |

- `cover.jpg` zaroori hai. Photos 3 se 5 rakhna best hai, 8 tak daal sakte ho.
- Agar `photo-6.jpg` jaisi file nahi hai to slider me bas wo nahi dikhegi. Koi error nahi aata.
- Phone se **landscape (aadi) photo** kheencho, 4:3 ratio apne aap hota hai. Ladi (portrait) photo upar-neeche se kat jayegi.
- Zaroori cheez (bed, window) photo ke **beech me** rakho.

### B. Website ki common photos  `images/site/`

| File | Kahan dikhti hai | Ratio | Best size | Kam se kam | Max file size |
|---|---|---|---|---|---|
| `hero-1.jpg` … `hero-4.jpg` | Pehli screen ka slideshow (4 photo, ek ek karke badalti hain) | **3:2** landscape | **2000 × 1333 px** | 1600 × 1067 | 400 KB |
| `life-band.jpg` | "Space to live, not just sleep" wali badi photo | **16:9** landscape | **1920 × 1080 px** | 1600 × 900 | 400 KB |
| `about.jpg` | About Us section ki photo | **4:5** portrait | **1200 × 1500 px** | 1000 × 1250 | 300 KB |
| `sharing-single.jpg` | "Single sharing" card | **4:3** | **1200 × 900 px** | 800 × 600 | 200 KB |
| `sharing-double.jpg` | "Double sharing" card | **4:3** | **1200 × 900 px** | 800 × 600 | 200 KB |
| `sharing-triple.jpg` | "Triple sharing" card | **4:3** | **1200 × 900 px** | 800 × 600 | 200 KB |
| `logo.png` | Header aur footer ka logo | koi bhi, **transparent PNG** | **800 px chaudai** | 400 px | 150 KB |
| `favicon.png` | Browser tab ka chhota icon | **1:1** square | **192 × 192 px** | 192 × 192 | 30 KB |
| `og-image.jpg` | WhatsApp/Google par link share karne par dikhne wali photo | **1.91:1** | **1200 × 630 px** | 1200 × 630 | 300 KB |
| `placeholder.jpg` | Agar kisi PG ki `cover.jpg` na mile to ye dikhegi. **Delete mat karo** | 4:3 | 1200 × 900 | – | – |

- Hero photos: mobile par photo ke **dono kinare kat jaate hain**, isliye main cheez beech me rakho. 4 hi files rakho (`hero-1` se `hero-4`).
- Logo ko dusre background par rakhne ke liye **transparent** hona zaroori hai (white box nahi).

### C. Gallery  `images/gallery/`

| File | Kahan dikhti hai | Ratio | Best size | Kam se kam | Max file size |
|---|---|---|---|---|---|
| `gallery-01.jpg` … `gallery-16.jpg` | "Real photos, as they are" gallery | **4:5** portrait | **1000 × 1250 px** | 800 × 1000 | 250 KB |

Caption aur category (Rooms / Washrooms / Common areas / Building) `data/gallery.json` me hain. Photo badalte waqt naam wahi rakho. Caption badalna ho to usi file me badlo, phir **build** chalao (section 5).

**Photo chhoti/compress kaise karein (free):** https://squoosh.app ya https://tinypng.com, JPG chuno, quality 75–82%.

---

## 4. PG ki details badalna / naya PG jodna

Sab kuch `data/pgs.json` me hai. Har PG ek block hai:

| Field | Matlab |
|---|---|
| `id` | Unique code (jaise `p63-2`). Do PG ka same nahi |
| `sector` | `"63"` jaise |
| `name`, `label` | Card par dikhne wala naam aur chhota label (jaise `Gali 7`) |
| `status` | `"live"` ya `"soon"` (coming soon) |
| `type` | `"Co-living"` ya `"Girls only"` |
| `price` | Sirf number, jaise `7500`. Price na ho to `null` likho, card par "Price on enquiry" dikhega |
| `opening` | Sirf coming soon PG ke liye. Jaise `"January 2027"`. Khaali `""` chhodo to "Opening soon" dikhega |
| `dirQuery` | (Optional) Directions ke liye Google par search hone wala naam+address |
| `address` | Poora address |
| `mapsUrl` | Google Maps ka share link |
| `lat`, `lng` | Map ke coordinates (directions inse seedhe PG par jaate hain) |
| `folder` | Is PG ka photo folder ka naam (`images/properties/<yahan>`) |

**Naya PG jodna:** 1) `images/properties/` me koi folder copy karke naya naam do, uski photos badlo. 2) `pgs.json` me ek block copy karke naya `id`, `folder`, details daalo. 3) Build chalao.

**Coming soon PG ka card:** coming soon PG ke card par photo ki jagah map, "Coming soon" badge, opening date (agar `opening` bhari ho) aur "Enquire about opening" button dikhta hai. Sirf `pgs.json` me block banao: `status: "soon"`, address, `opening`. Photos ki zaroorat nahi.

**Coming soon PG ko live karna:** `status` ko `"live"` karo, `type` `"Co-living"`, `price` daalo, folder me `cover.jpg` + `photo-1.jpg`… daalo, build chalao.

---

## 5. Build chalana (jab data badalo)

Photos replace karne ke baad **build ki zaroorat nahi** hai, bas refresh karo.
Sirf tab build chalao jab `pgs.json` ya `gallery.json` badla ho:

```
python tools/build.py
```
(Python 3 chahiye. Aur kuch install nahi karna.) Chalane par `index.html` naya ban jata hai aur kisi photo ki kami ho to **WARNING** dikhata hai.
Build nahi chalana aata? Mujhe (8755596659) `pgs.json` bhej do, main nayi `index.html` bana dunga.

---

## 6. Photo badalne ke baad dikhe nahi? (check karo)

- Naam bilkul same hai? (`cover.jpg`, `Cover.JPG` nahi)
- Sahi PG ke folder me rakhi hai?
- Browser me **Ctrl + F5** (phone me: browser ka cache clear) karo. Purani photo cache me reh jaati hai.
- Website par logo wali cream photo dikhe to us PG ki `cover.jpg` missing hai.

---

## 7. Abhi aapko confirm karna baaki hai

1. **Sector 59 ke dono PG** ka address "Mamura, Sector 66" hai. Naam "Sector 59" rakha hai. Kya sahi hai?
2. **Plot 100 aur 101** ka map link/coordinates ek hi hain. 101 ka alag pin ho to `pgs.json` me daalo.
3. **Gali 10 (Girls) ka map link** Google par "Bite440" naam ki jagah par khulta hai. PG ka apna listing link do.
4. Coming soon PGs ke (58, 63 D-419, 66 Kailash Hospital) map links aur coordinates.
5. Pin code: office ke liye Google par 201316, hamare data me 201301.
6. Price "per person" hai ya room ka? Abhi sirf "/ month" likha hai.
7. Instagram link (`instagram.com/pgwalaah`) aur Google reviews ka asli review link.
8. **Sector 70 (BH 118)** ka starting price. Abhi `null` hai, to card par "Price on enquiry" dikh raha hai. Price bhej do, `pgs.json` me daal dunga.
9. Privacy Policy aur Terms ke pages abhi nahi bane. Launch se pehle zaroor banane hain.
