# Assessment

## Aandachtspunten:

- Material_scraper.py & helpers.py &  link_scraper.py: Ik ben trots op dat ik uit heb gezocht hoe selenium werkt, en hoe ik daarmee data kan verzamelen. Ik wilde dit echt graag leren en ben blij dat het is gelukt, en dat het weet hoe het op knopjes moet klikken (helpers.py handle_popups)

- In  material_scraper.py specifiek ben ik trots op de logica. In brand_data wordt een file voor dataverzameling geopend en per brand de open_brand_links functie uitgevoerd. In open brand links roept hij per link dan weer defind_materials functie aan, en slaat hij per link de gevonden materialen aan. Ik wilde graag de complexity laag houden zoals ik in programmeren 2 had geleerd, dus probeer ik niet meer dan 1 loop per functie te gebruiken. 

- In material_scraper.py ben ik ook trots in hoe ik de data pak en doorgeef, ik heb een throwback gedaan naar datarepresentaties en een regular expression gebruikt om de percentages en materialen uit elkaar te halen. Ook onderscheid ik tussen de material term (e..g materiaal buitenlaag) en de material value (e..g 50% katoen) in het begin, wat erg geholpen heeft bij verzameling en later bij analyse.

- Import.py float-opvangnet, lines 48-60: Ik had onthouden dat floating point precision een probleem kan zijn als je floats direct met elkaar vergelijkt. Omdat ik hier wel moest kijken of de percenatges gelijk waren, heb ik dus een soort vangnet gemaakt waarbij hij het percentage naar een string omzet en deze string vergelijkt in plaats van de float zelf. 

- Filter_data.py: Ik ben trots dat ik in filter_data.py een functie adjust_percentage heb gebouwd voor het normaliseren van percentages die hoger zijn dan 100%, zodat de data iets meer intern consistent is. Ik kon natuurlijk niet volledig wetenschappelijk te werk gaan want daar was geen tijd voor, maar dit maakt de dataset wel een stuk beter.

- CSS: Hier word ik waarschijnlijk niet op beoordeeld, maar ik ben echt trots op mijn CSS. Ik heb ooit een keer een cursus hierin gevolgd, en hoewel ik veel vergeten was, mijn aanpak vrij ongestructureerd was, en er af en toe een element heel ver rechts zit of ineens heel klein is, vind ik de website echt mooi geworden.

---

## Beslissingen

### 1. Het structureren en verzamelen van data:

Voor mijn material scraper moet ik kiezen hoe ik mijn data zou verzamelen en zou structureren. Ik wist dat ik het wilde laten lijken op de books opdracht, met postgreSQL, models, en een import bestand.

Terwijl ik de web scraper aan het bouwen was, moet ik kiezen hoe ik mijn data zou structureren als ik het verzameld had. Ik had eerst een soort interne models.py in material_scraper, waarbij ik alle tabellen met pandas in zou voeren. Dit was uiteindelijk niet handig omdat ik me realiseerde dat het dan dubbelop zou zijn, dus ik heb dit en alle logica die hierbij hoorde weggehaald. Ik denk dat dit een goede keuze is geweest, aangezien models.py een eenmalig overzicht biedt van hoe de data ingeladen wordt. 

### 2. Selenium in plaats van beautifulsoup

Ik heb ervoor gekozen om Selenium te gebruiken in plaats van beautiful soup, omdat Selenium perfect paste bij wat ik wilde doen, namelijk het inladen en scrapen van dynamische websites (met dynamische elementen). Beautiful soup is beter voor statische sites, wat niet goed werkt voor het scrapen van een website als Zalando. 

### 3. Omgaan met de scraper

De scraper werkt goed, maar is langzaam en als je de webdriver niet in beeld hebt ook heel erg prone to errors. Om dit te verhelpen heb ik een paar maatregelen genomen:
- Het opslaan van safety_files voor de urls, en het regel-per-regel opslaan van scraped.txt
- Het toepassen van filters die none values weghalen en eventuele andere gemaakte fouten weghalen
- Het constant in beeld houden van de webdriver (want dan werkt hij het beste!)
- Een limiet zetten op het aantal gescrapede items
De filters zijn het belangrijkst geweets in dit proces, en dragen enorm bij aan de consistentie van de data. Zonder was de database vol gaten geweest. De limiet op het aantal items vond ik jammer, omdat ik graag zo veel mogelijk data wilde scrapen, maar dan had ik mijn computer voor dezelde aantal merken 5 dagen aan moeten laten staan.

### 4. Data filteren

Ik had eerst de filter voor de percentages die ik hiebroven noem in scores.py staan, dus pas nadat alles in de database gezet was. Ik realiseerde me dat dat alles ingewikkelder maakte, en dat het veel simpeler zou zijn om dit op te ruimen voordat alles de database in ging. Dit heeft werkt gescheeld qua aanpassingen in scores.py, en ziet er nu veel netter uit.

### 5. Many-to-many tabel voor ItemMaterials

Ik dacht eerst dat ik 1 tabel kon maken met items, materialen, percentages, en alles wat nu in de 3 tabellen Items, Materials, en ItemMaterials staat. Ik had getipt gekregen om een many-to-many tabel tussen Items en Materials te maken om dingen overzichtelijk te houden, en met wat uitzoekwerk is dit gelukt. SQLAlchemy geeft wel waarschuwingen over de risico's van een many-to-many tabel als het gaat om nieuwe data importeren, maar dit doe ik in principe (nog) niet in mijn app. Ik moet wel kijken hoe het zal gaan als ik het wel doe. In ieder geval maakte het het berekenen van de scores een stuk makkelijker, omdat ik per tabel kon krijgen wat ik nodig had, en niet in 1 tabel met hele specifieke queries moest zoeken.