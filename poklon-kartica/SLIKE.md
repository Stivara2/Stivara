# Poklon kartica: slike, animacije i stvari za proveru

Sve slike idu u folder `poklon-kartica/slike/`, pod tačno ovim imenima. Dok slike nema, na stranici stoji siva površina sa imenom fajla, pa se vidi šta fali. Kad ubacite fajl, siva površina sama nestaje i ništa u HTML-u ne treba menjati.

## Spisak slika

| # | Ime fajla | Gde je na stranici | Veličina (px) | Šta da bude na slici |
|---|-----------|--------------------|---------------|----------------------|
| 01 | `01-hero-poklon-kartica.webp` | Vrh stranice, desno od naslova | 1600 × 1200 (4:3) | Kartica u ruci, poklon kesa ili kartica uz patike. Najvažnija slika. |
| 02 | `02-kartica-prednja.png` | Sekcija „Bez fiksnih iznosa“, levo | 1200 × 757 (kao bankovna kartica) | Prednja strana kartice, ravno, bez pozadine (PNG sa providnom pozadinom). U donji desni ugao stranica sama upisuje iznos, pa tu ostavite prazno. |
| 03 | `03-korak-kupovina.webp` | „Kako funkcioniše“, korak 1 | 400 × 400 | Ikonica ili mala ilustracija: kasa, kupovina. Prikazuje se kao krug. |
| 04 | `04-korak-poklon.webp` | „Kako funkcioniše“, korak 2 | 400 × 400 | Poklon, uručivanje. Krug. |
| 05 | `05-korak-kupovina-radnja.webp` | „Kako funkcioniše“, korak 3 | 400 × 400 | Patike, kesa, radnja. Krug. |
| 06 | `06-firme.mp4` + `06-firme.webm` + `06-firme-poster.webp` | Sekcija „Za firme“, desno | 1500 × 1200 (5:4) | Animacija ili kratak snimak: tim u kancelariji, kutija sa karticama u kovertama. Poster je prvi kadar kao slika. |

Ako za 06 nemate video, stavite samo `06-firme-poster.webp`: prikazaće se kao obična slika.

## Animacije: koji format

Nisam mogao da otvorim djaksport.me iz ovog okruženja (mreža ga blokira), pa nisam proverio koji tačno format oni koriste. Preporuka važi u svakom slučaju:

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

Ako želite da animacija bude i na vrhu stranice (slika 01), zamenite `<img>` u hero delu istim `<video>` blokom kao kod slike 06.

## Pre objave proverite (izmislio sam radi primera)

Ovo su tvrdnje koje sam upisao da stranica izgleda završeno. Potvrdite ih ili izmenite:

- **Kontakt za firme:** `firme@djaksport.rs` i telefon `+381 00 000 0000` su izmišljeni (u kodu označeni sa `TODO`).
- **Forma za firme** sada samo proverava polja i prikaže „Hvala“. Ne šalje se nigde dok je ne povežete sa e-mailom, CRM-om ili backendom.
- „Posebni uslovi / popusti za veće porudžbine“
- „Predračun i faktura na firmu, plaćanje virmanski“
- „Dostava na adresu firme, i u druge gradove“, „poklon koverte“
- „Ponuda obično u roku od jednog radnog dana“
- Česta pitanja: rok važenja (stoji `[UPISATI ROK]`), deljenje iznosa na više kupovina, provera stanja, zamena za gotovinu, izgubljena kartica.

## Spisak radnji

Podaci su iz `raspodela_radnji_.xlsx` (62 radnje, 36 gradova) i upisani su u `index.html`, u promenljivu `RADNJE` na dnu fajla.

- Pod **Beograd** su grupisani i Zemun, Novi Beograd, Surčin, Lazarevac, Obrenovac, Leštane i Mladenovac (sa nazivom dela grada iznad adrese).
- THE SPOT i Đak Premium radnje imaju oznaku.
- U tabeli isti broj telefona imaju dve radnje: **069/8284340** (Kikinda i Leštane) i **069/8285302** (Velika Plana i Subotica). Verovatno greška u tabeli, proverite.
