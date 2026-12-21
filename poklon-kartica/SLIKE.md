# Poklon kartica: slike, animacije i stvari za proveru

Sve slike se učitavaju direktno sa djaksport.com (adrese su u `index.html`). Folder `poklon-kartica/slike/` trenutno nije potreban.

## Spisak slika

| # | Ime fajla | Gde je na stranici | Veličina (px) | Šta da bude na slici |
|---|-----------|--------------------|---------------|----------------------|
| 01 | povezana sa djaksport.com: `Gift_1200x1200.jpg` | Vrh stranice, desno od naslova | 1200 × 1200 | Ubačeno ✓ |
| 02 | povezana sa djaksport.com: `Gift2_1200x1200.jpg` | Sekcija „Poklon za ceo tim“, desno | 1200 × 1200 | Ubačeno ✓ |
| 03 | povezana sa djaksport.com: `03-osoba-trkacica.jpg` | „Za svakoga na vašem spisku“ | 900 × 1125 | Ubačeno ✓ |
| 04 | povezana sa djaksport.com: `04-osoba-mali-fudbaler.jpg` | „Za svakoga na vašem spisku“ | 900 × 1125 | Ubačeno ✓ |
| 05 | povezana sa djaksport.com: `05-osoba-tata.jpg` | „Za svakoga na vašem spisku“ | 900 × 1125 | Ubačeno ✓ |

Kartica u sekciji „Ni 3.000, ni 5.000… Tačno koliko želite“ je napravljena u kodu (crno-crveni prelaz) i ne treba joj slika. Iznos se na njoj menja dok kupac kuca.

## Animacije: koji format

Djaksport.me blokira automatsko čitanje (Cloudflare), pa nisam mogao da proverim koji tačno format oni koriste. Preporuka važi u svakom slučaju:

- **Ne koristite pravi .gif.** GIF je 5 do 10 puta veći od videa iste dužine, ima samo 256 boja i usporava stranicu na telefonu.
- **Koristite MP4 (H.264) + WebM**, bez zvuka, 3 do 8 sekundi, u petlji. U HTML-u je već spremno: `<video autoplay muted loop playsinline>`, ponaša se tačno kao gif.
- Ciljna veličina: ispod 1,5 MB po fajlu. Iz Photoshopa/After Effectsa izvezite MP4, a WebM možete dobiti ovako:
  ```bash
  ffmpeg -i 01-hero.mp4 -c:v libvpx-vp9 -b:v 0 -crf 34 -an 01-hero.webm
  ```
- Za slike sa providnom pozadinom (02) može i **animirani WebP**: isto ime fajla, ista `<img>` oznaka, ništa se ne menja.
- Ako imate gotov gif, pretvorite ga:
  ```bash
  ffmpeg -i animacija.gif -movflags faststart -pix_fmt yuv420p -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" 01-hero.mp4
  ```

Ako je slika 01 ili 02 animacija, u `index.html` zamenite `<img …>` za tu sliku ovim (ime prilagodite):

```html
<video autoplay muted loop playsinline poster="slike/01-hero.webp" width="1200" height="1200">
  <source src="slike/01-hero.webm" type="video/webm">
  <source src="slike/01-hero.mp4" type="video/mp4">
</video>
```

Za 02 (kartice bez pozadine) video ne može biti providan u svim pregledačima. Tu je bolje animirani WebP sa providnom pozadinom, ili video sa istom tamnom pozadinom kao blok (#111).

## Pre objave proverite

Potvrđeno: rok važenja 12 meseci, kontakt za firme `veleprodaja@djaksport.com`, bez telefona za firme.

Još je moj predlog i treba ga potvrditi ili izmeniti:

- **Forma za firme** samo proverava polja i prikaže „Hvala“. Ništa se ne šalje dok je ne povežete sa e-mailom, CRM-om ili backendom. Najbrže rešenje je servis za forme koji šalje upit na veleprodaja@djaksport.com.
- „Količinski popust / bolji uslovi za veće porudžbine“
- „Predračun i faktura na firmu, plaćanje virmanom“
- „Kartice na adresu firme ili preuzimanje u radnji“, „kartica se dobija odmah na kasi“
- „Ponuda najkasnije narednog radnog dana“
- Česta pitanja: deljenje iznosa na više kupovina, provera stanja, zamena za novac.

## Spisak radnji

Podaci su iz `raspodela_radnji_.xlsx` i upisani su u `index.html`, u promenljivu `RADNJE` na dnu fajla. U tabeli su 62 radnje u 36 gradova, a na stranici piše 64 (po vašem podatku). **Dve radnje fale u tabeli**: pošaljite ih i dodaću ih u spisak.

- Gradovi su prikazani u mreži, jedan pored drugog. Klik na grad otvara njegove radnje odmah ispod tog reda; pretraga radi po gradu, TC-u i adresi.
- Pod **Beograd** su grupisani i Zemun, Novi Beograd, Surčin, Lazarevac, Obrenovac, Leštane i Mladenovac (sa nazivom dela grada iznad adrese).
- THE SPOT i Đak Premium radnje imaju oznaku.
- U tabeli isti broj telefona imaju dve radnje: **069/8284340** (Kikinda i Leštane) i **069/8285302** (Velika Plana i Subotica). Verovatno greška u tabeli, proverite.
