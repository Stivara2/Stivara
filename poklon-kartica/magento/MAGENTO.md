# Kako da okačite poklon karticu na Magento

Za Magento se koristi fajl **`poklon-kartica-magento.html`** iz ovog foldera, ne `index.html`.

`index.html` je samostalna stranica za pregled. Njen CSS menja `body`, naslove i linkove na celoj strani, pa bi na sajtu poremetio header, meni i footer. U Magento verziji je sav stil zatvoren u `#djak-poklon` i ne dira ništa izvan stranice. Proverio sam to u test stranici sa stilovima Luma teme.

Nazivi u adminu su na engleskom, jer je admin najčešće na engleskom.

---

## 1. Napravite CMS stranicu

**Content → Elements → Pages → Add New Page**

| Polje | Vrednost |
|---|---|
| Enable Page | **Yes** (za proveru koristite privremeni URL, vidi dole) |
| Page Title | `Poklon kartica` |
| Content → Content Heading | **ostavite prazno** (inače Magento iznad stranice ispiše još jedan naslov) |
| Search Engine Optimization → URL Key | prvo **`poklon-kartica-test`**, posle provere **`poklon-kartica`** |
| Meta Title | `Poklon kartica | Đak Sport` |
| Meta Description | `Đak Sport poklon kartica: vi upišete iznos, on bira patike, jaknu ili opremu. Posebna ponuda za firme. Važi u 62 Đak Sport i THE SPOT radnje u Srbiji.` |
| Page in Websites | **samo srpski store view** (ako su .com i .me na istom Magentu, nemojte izabrati „All Store Views“) |
| Design → Layout | **Page -- Full Width** ako postoji, inače **1 column** |

> Ako dobijete grešku da URL ključ već postoji, verovatno ga koristi crnogorska stranica. To nije problem dok su dodeljene različitim store view-ovima.

## 2. Ubacite sadržaj

Otvorite `poklon-kartica-magento.html` u Notepadu ili VS Code-u, označite **sve** (Ctrl+A) i kopirajte. Gde lepite zavisi od toga da li imate Page Builder.

### A) Ako vidite Page Builder (prevlačenje elemenata)

1. U sekciji **Content** kliknite **Edit with Page Builder**.
2. Ako na platnu već postoji prazan **Row**, otvorite njegova podešavanja (zupčanik). Ako ne postoji, prevucite **Layout → Row**.
   - **Appearance: Full Width** (ili Full Bleed)
   - Margins and Padding: sve **0**
3. Iz **Elements** prevucite **HTML Code** u taj Row.
4. Otvorite HTML Code (zupčanik), nalepite ceo sadržaj i kliknite **Save**.
5. Na platnu Page Builder-a stranica neće izgledati kao prava. To je normalno, pravi izgled se vidi na sajtu.

### B) Ako nemate Page Builder (obično polje za tekst)

1. U sekciji **Content** kliknite **Show / Hide Editor**, tako da vidite čist HTML, a ne vizuelni editor.
2. Nalepite ceo sadržaj.
3. **Ne vraćajte vizuelni editor pre čuvanja.** Vizuelni editor (TinyMCE) briše `<style>` i `<script>`, pa stranica ostaje bez izgleda i bez harmonike gradova.

Kliknite **Save**.

## 3. Forma za firme

Forma šalje upit preko **ugrađene Magento kontakt forme** (`/contact/index/post/`). Ništa dodatno ne treba instalirati. Sva polja (firma, kontakt osoba, telefon, e-mail, broj kartica, iznos, napomena) stižu kao jedna poruka koja počinje sa „UPIT ZA POKLON KARTICE (firme)“.

Proverite u **Stores → Configuration → General → Contacts**:

- **Contact Us → Enable Contact Us: Yes**
- **Email Options → Send Emails To**: ostaje postojeća adresa, ne menjajte je.

Upiti firmi stižu na tu adresu, zajedno sa običnim porukama sa stranice Kontakt. Da bi završili na veleprodaji, osoba koja upravlja tim sandučetom treba da napravi **pravilo za prosleđivanje**:

- **Uslov:** tekst poruke sadrži `UPIT ZA POKLON KARTICE`
- **Radnja:** prosledi na `veleprodaja@djaksport.com` (i, po želji, premesti u poseban folder)

Gde se pravi:
- **Gmail / Google Workspace:** Settings → Filters and Blocked Addresses → Create a new filter → u polje „Has the words“ upišite `"UPIT ZA POKLON KARTICE"` → Forward it to. Adresa za prosleđivanje mora prvo da se potvrdi u Settings → Forwarding.
- **Outlook / Microsoft 365:** Settings → Mail → Rules → Add new rule → Condition: Message body includes `UPIT ZA POKLON KARTICE` → Action: Forward to.
- **Drugi mejl servisi** (cPanel, hosting): Email Filters, sa istim uslovom i radnjom.

Ako je pravilo dobro podešeno, probni upit iz koraka 5 stiže na oba sandučeta.

Posle slanja Magento prebacuje kupca na stranicu **Kontakt** sa svojom standardnom porukom zahvalnosti. Tako radi ugrađena forma.

**Ako forma ne prolazi:** proverite **Stores → Configuration → Security → Google reCAPTCHA Storefront → Enable for Contact Us**. Ako je uključeno, Magento odbija formu bez reCAPTCHA provere. Javite mi pa ću je prilagoditi.

## 4. Očistite keš

**System → Cache Management → Flush Magento Cache.** Ako koristite Varnish ili Cloudflare, očistite i tamo, ili sačekajte da keš istekne.

## 5. Proverite pre objave

Magento ne prikazuje isključene CMS stranice ni adminu (vraća 404). Zato stranica prvo ide na privremenu adresu, za koju niko ne zna. Otvorite `https://www.djaksport.com/poklon-kartica-test` (ili adresu srpskog sajta) i proverite:

- [ ] Header, meni i footer izgledaju kao i na ostalim stranicama.
- [ ] Crna sekcija na vrhu i tamna sekcija „Za firme“ idu od ivice do ivice ekrana.
- [ ] Iznos na kartici se menja kad kucate u polje „Upišite iznos“.
- [ ] Klik na grad (npr. Niš) otvara radnje ispod tog reda.
- [ ] Pretraga „spot“ prikazuje Beograd, Novi Sad i Valjevo.
- [ ] Crveno dugme „Za firme“ na desnoj ivici vodi do sekcije za firme.
- [ ] Probni upit iz forme stigne na kontakt adresu i prosledi se na veleprodaja@djaksport.com.
- [ ] Sve isto proverite na telefonu.

Kad je sve u redu, promenite URL Key u **`poklon-kartica`**, sačuvajte i ponovo očistite keš. Ako Magento pita da li da napravi preusmerenje (Create Permanent Redirect), možete isključiti, jer test adresu niko nije koristio.

## 6. Link do stranice

Dodajte link `/poklon-kartica` tamo gde kupci gledaju: u glavni meni, footer ili baner na početnoj. Kako se to radi zavisi od teme i mega menija (najčešće **Content → Blocks** ili modul za meni).

---

## Ako nešto ne izgleda kako treba

| Problem | Uzrok i rešenje |
|---|---|
| Stranica je bez stila, običan tekst | Vizuelni editor je obrisao `<style>`. Ponovite korak 2 sa isključenim editorom. |
| Gradovi se ne prikazuju | Vizuelni editor je obrisao `<script>`. Isto rešenje. |
| Sa strane postoje beli rubovi | Row u Page Builder-u nije Full Width sa paddingom 0, ili tema ima dodatni omotač. Pošaljite mi screenshot. |
| Iznad stranice stoji dupli naslov | Popunjeno je polje Content Heading. Ispraznite ga. |
| Fontovi su obični (Arial) | Content Security Policy blokira Google Fonts. Programer treba da doda `fonts.googleapis.com` i `fonts.gstatic.com` u CSP whitelist. Isto važi i za inline skripte, ako je CSP u strogom režimu. |

## Kasnije izmene

Ne menjajte HTML direktno u Magentu. Izmene radite u `index.html`, pa iz foldera `poklon-kartica` pokrenite:

```bash
python3 napravi_magento.py
```

Skripta ponovo pravi `magento/poklon-kartica-magento.html`, koji onda nalepite preko starog sadržaja (korak 2).
