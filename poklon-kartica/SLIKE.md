# Poklon kartica: slike, animacije i stvari za proveru

Sve slike idu u folder `poklon-kartica/slike/`, pod tačno ovim imenima. Dok slike nema, na stranici stoji siva površina sa imenom fajla, pa se vidi šta fali. Kad ubacite fajl, siva površina sama nestaje i ništa u HTML-u ne treba menjati.

## Spisak slika

| # | Ime fajla | Gde je na stranici | Veličina (px) | Šta da bude na slici |
|---|-----------|--------------------|---------------|----------------------|
| 01 | `01-hero.webp` | Vrh stranice, desno od naslova „Poklon koji uvek pogodi broj“ | 1200 × 1200 (kvadrat) | Kao kod djaksport.me: patike, poklon kutija, kapa i lepeza kartica. Najvažnija slika. Može biti i animacija (vidi dole). |
| 02 | `02-kartica.webp` | „Jedna kartica. Hiljade izbora.“, u sva tri polja (ista slika) | 900 × 567 | Prednja strana kartice, **bez upisanog iznosa**. Stranica sama ispisuje „npr. 3.000 RSD“ u donji desni ugao. |
| 03 | `03-firme-kartice.png` | Tamni blok „Poklon za ceo tim“, desno | 1000 × 1000, **providna pozadina** | Lepeza ili gomila od 6 do 8 kartica, kao na crnogorskoj stranici. |
| 04 | `04-osoba-trkacica.webp` | „Za svakoga na vašem spisku“, prva kartica | 900 × 1200 (uspravno) | Devojka trči zimi. |
| 05 | `05-osoba-mali-fudbaler.webp` | isto, druga kartica | 900 × 1200 | Dete otvara poklon (kopačke), porodica, Nova godina. |
| 06 | `06-osoba-tata.webp` | isto, treća kartica | 900 × 1200 | Stariji muškarac u jakni, planina. |

Kartica u sekciji „Ni 3.000, ni 5.000… Tačno koliko želite“ je napravljena u kodu (crno-crveni prelaz) i ne treba joj slika. Iznos se na njoj menja dok kupac kuca.

Kod fotografija 04–06 donja trećina ide ispod teksta, pa važni delovi (lice, patike) treba da budu u gornje dve trećine.

## Animacije: koji format

Djaksport.me blokira automatsko čitanje (Cloudflare), pa nisam mogao da proverim koji tačno format oni koriste. Preporuka važi u svakom slučaju:

- **Ne koristite pravi .gif.** GIF je 5 do 10 puta veći od videa iste dužine, ima samo 256 boja i usporava stranicu na telefonu.
- **Koristite MP4 (H.264) + WebM**, bez zvuka, 3 do 8 sekundi, u petlji. U HTML-u je već spremno: `<video autoplay muted loop playsinline>`, ponaša se tačno kao gif.
- Ciljna veličina: ispod 1,5 MB po fajlu. Iz Photoshopa/After Effectsa izvezite MP4, a WebM možete dobiti ovako:
  ```bash
  ffmpeg -i 06-firme.mp4 -c:v libvpx-vp9 -b:v 0 -crf 34 -an 06-firme.webm
  ```
- Za male animirane ikonice (koraci 03–05) može i **animirani WebP**: isto ime fajla, ista `<img>` oznaka, ništa se ne menja.
- Ako imate gotov gif, pretvorite ga:
  ```bash
  ffmpeg -i animacija.gif -movflags faststart -pix_fmt yuv420p -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" 06-firme.mp4
  ```

Ako je slika 01 ili 03 animacija, u `index.html` zamenite `<img …>` za tu sliku ovim (ime prilagodite):

```html
<video autoplay muted loop playsinline poster="slike/01-hero.webp" width="1200" height="1200">
  <source src="slike/01-hero.webm" type="video/webm">
  <source src="slike/01-hero.mp4" type="video/mp4">
</video>
```

Za 03 (kartice bez pozadine) video ne može biti providan u svim pregledačima. Tu je bolje animirani WebP sa providnom pozadinom, ili video sa istom tamnom pozadinom kao blok (#111).

## Pre objave proverite (izmislio sam radi primera)

Ovo su tvrdnje koje sam upisao da stranica izgleda završeno. Potvrdite ih ili izmenite:

- **Kontakt za firme:** `firme@djaksport.rs` i telefon `+381 00 000 0000` su izmišljeni (u kodu označeni sa `TODO`).
- **Forma za firme** sada samo proverava polja i prikaže „Hvala“. Ne šalje se nigde dok je ne povežete sa e-mailom, CRM-om ili backendom.
- „Posebni uslovi / popusti za veće porudžbine“
- „Predračun i faktura na firmu, plaćanje virmanski“
- „Kartice na adresu firme ili preuzimanje u radnji“, „kartica se dobija odmah na kasi“
- „Ponuda najkasnije narednog radnog dana“, „radnim danima 08–16h“
- Rok važenja „12 meseci“ u brojkama na vrhu stranice
- Česta pitanja: rok važenja (stoji `[UPISATI ROK]`), deljenje iznosa na više kupovina, provera stanja, zamena za gotovinu, izgubljena kartica.

## Spisak radnji

Podaci su iz `raspodela_radnji_.xlsx` (62 radnje, 36 gradova) i upisani su u `index.html`, u promenljivu `RADNJE` na dnu fajla.

- Pod **Beograd** su grupisani i Zemun, Novi Beograd, Surčin, Lazarevac, Obrenovac, Leštane i Mladenovac (sa nazivom dela grada iznad adrese).
- THE SPOT i Đak Premium radnje imaju oznaku.
- U tabeli isti broj telefona imaju dve radnje: **069/8284340** (Kikinda i Leštane) i **069/8285302** (Velika Plana i Subotica). Verovatno greška u tabeli, proverite.
