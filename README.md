# Nederlandse gameprijzen 2026

Deze dataset van GoCDKey.nl bevat een maandelijkse prijsindex voor pc-games en een afzonderlijke prijspeiling voor pc en Xbox in Nederland. De bestanden gebruiken UTF-8, komma’s als kolomscheiding en een punt als decimaalteken. Prijzen staan in euro’s.

## Bestanden

| Bestand | Inhoud | Periode |
| --- | --- | --- |
| [Console retail & digitaal NL (1 dec 2026)](console-retail-2026-12-01.csv) | 876 actuele winkelprijzen over 180 PS5-, Nintendo Switch/Switch 2- en Xbox-games (bol.com, Amazon.nl, Coolblue, MediaMarkt, Joybuy.nl, Nedgame, PlayStation Store, Nintendo eShop) | 1 december 2026 |
| [Actuele top 50 deals (wekelijks bijgewerkt)](deals-latest.csv) | Laatste automatische weekexport uit `/api/v1/deals.json` (archief: [`deals-2026-12-07.csv`](deals-2026-12-07.csv)) | 2026-12-07 |
| [Prijsindex](prijsindex-2026-11-27.csv) | 12 maandstanden voor een vast mandje van 166 populaire pc-basisspellen | December 2025 tot en met november 2026 |
| [Winkelaanbiedingen](aanbiedingen-2026-11-23.csv) | 150 prijzen onder 37 winkelnamen voor zes pc- en zes Xbox-edities | Momentopname van 23 november 2026 |
| [Top 50 deals (30 nov 2026)](deals-2026-11-30.csv) | Actuele top 50 Nederlandse pc-game aanbiedingen uit `/api/v1/deals.json` | 30 november 2026 |

## Maandelijkse prijsindex

GoCDKey neemt per spel per dag de laagste prijs bij een officiële winkel. De maandprijs per spel is het gemiddelde van die dagprijzen. Het indexcijfer is het meetkundig gemiddelde van de verhoudingen tussen de maandprijzen per spel en hun prijzen in december 2025, vermenigvuldigd met 100. De gemiddelde prijs in euro’s is een afzonderlijke maat. De mand telt 166 spellen en december 2025 heeft indexstand 100. De novemberstand is voorlopig en omvat gegevens tot en met 26 november. Prijzen van keyshops vallen buiten deze index.

- `maand` en `basismaand` gebruiken `JJJJ-MM`.
- `prijsindex` geeft de gepubliceerde stand, afgerond op één decimaal.
- `gemiddelde_laagste_officiele_prijs_eur` geeft de gepubliceerde gemiddelde prijs in euro’s.
- `aantal_games_in_mandje` geeft de vaste omvang van het mandje.
- `voorlopig` geeft aan of de meetmaand nog loopt.
- `bron` verwijst naar de oorspronkelijke tabel en de selectiecriteria.

## Momentopname voor pc en Xbox

Elke rij bevat het spel, platform, de winkel, het winkeltype, de basisprijs, activatie, regio, editie, voorraadstatus en controletijd. `bronpagina` en `bron_api` verwijzen naar het spel. Tijdstempels eindigend op `Z` staan in UTC. In Nederland viel het peilmoment op 23 november rond 00.56–00.57 uur. Kortingscodes en afrekentoeslagen vallen buiten de peiling. De selectie is bruikbaar voor vergelijking van de opgenomen edities op dat ene meetmoment.


## Console-prijspeiling Nederland (1 december 2026)

`console-retail-2026-12-01.csv` bevat 876 winkelprijzen over 180 populaire fysieke en digitale consolegames in Nederland (381 PS5-rijen, 430 Nintendo Switch / Switch 2-rijen en 65 Xbox-rijen), gemeten bij o.a. MediaMarkt, Amazon.nl, Coolblue, bol.com, Joybuy.nl, Intertoys, Nedgame, PlayStation Store en Nintendo eShop. Inclusief verzendkosten (`shipping_eur`), fysiek/digitaal formaat (`format`) en directe link naar de actuele vergelijkingspagina op [Gocdkey.nl](https://gocdkey.nl).

## Bronnen en gebruik

- [Open data van GoCDKey.nl](https://gocdkey.nl/data) voor de oorspronkelijke export, velden en bronvermelding.
- [Perskit & citeerbaar onderzoek](https://gocdkey.nl/pers) en [Betrouwbare keyshops & kassa-btw](https://gocdkey.nl/betrouwbare-keyshops) (Linktool B.V., zelfstandig en niet gelieerd aan gocdkeys.com).
- [GoCDKey.nl-prijsindex](https://gocdkey.nl/prijsindex) voor de maandstanden, methode en beperkingen.
- [Zo vergelijkt GoCDKey prijzen](https://gocdkey.nl/prijsvergelijking-werkwijze) voor winkeltypen, prijsbronnen en activering.
- [Openbare prijskaarten van 23 november](https://hatseflatsh.github.io/gocdkey-prijsonderzoek/metingen/2026-11-23/) voor de oorspronkelijke peiling per editie.

Je mag de indexcijfers gebruiken met de bronvermelding **GoCDKey.nl-prijsindex**. Vermeld bij hergebruik van winkelrijen **GoCDKey.nl**, de gamepagina uit `bronpagina` en het peilmoment. De winkelprijzen zijn afkomstig van winkels, IsThereAnyDeal en productfeeds van keyshops. Controleer de actuele prijs bij de winkel voordat je koopt.

## English summary

This release contains 12 monthly observations for an index of 166 popular paid PC base games, with December 2025 set to 100, plus one archived observation of 150 individual offers covering six PC and six Xbox editions. The index covers authorised retailers only. November 2026 is provisional through 26 November. The separate offer snapshot was taken at approximately 00:56–00:57 Dutch time on 23 November 2026 and includes both authorised retailers and keyshops. The prices are in EUR and exclude checkout fees and separate coupon codes.
