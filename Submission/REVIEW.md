**Reviewer:**  
- Ivana Momcilovic

---

## 1. **Bestandsbeheer & Opslaglocaties**

**Probleem**
Alle gegenereerde bestanden zoals `urls_{brand}.txt` en `scraped_filtered.txt` worden opgeslagen in dezelfde map als de scripts. Dit maakt het project rommelig en minder overzichtelijk.

**Verbetering**
Zorg dat alle outputbestanden worden opgeslagen in een aparte submap, bijvoorbeeld `data/`.

**Afweging**
Het nadeel is dat alle paden moeten worden aangepast, maar dit is beperkt werk en maakt de code veel netter. 
Echter is dat voor nu met de tijd een te groot risico, omdat ik bang ben dat ik iets zou missen en de code helemaal niet meer zou kloppen

**Voorbeeld**
```python
data_folder = os.path.join(os.path.dirname(__file__), "data")
filename = os.path.join(data_folder, f"urls_{brand}.txt")
````

---

## 2. **Trage Website door Inefficiënte Logica**

**Probleem**
De website laadt traag doordat de scraping- en score-logica pas na het laden van de pagina wordt uitgevoerd

**Verbetering**
Verplaats het genereren van scores naar een aparte fase na het scrapen en sla de resultaten op in de database. De website laadt dan enkel bestaande data.

**Afweging**
Maakt de frontend veel sneller. Nadeel is dat er dan weer een hele database ingeladen moet worden, en dat je hier aan moet kunnen blijven toevoegen, wat 
ingewikkelder is dan create.py steeds alles laten droppen en opnieuw laten maken. DIt moet goed geïntegreerd worden, en dat zou tijd kosten die ik nu voor de afronding van het project niet heb

**Voorbeeld**
Voor iedere score wordt in app.y al een class aangemaakt per brand. In plaats van dit in de app te doen, kan ik dit een aparte import pipeline maken die de structuur toevoegt. in de huidige models.py zou ik de scores
aan de "Brand" tabel toevoegen, en de scores eerst gewoon "None" laten zijn in import.py. Dan zou ik een aparte file maken waarin per brand de scores worden berekend en worden opgeslagen, en dit meegeven aan import.py.

---

## 3. **Nieuw merk toevoegen is lastig**

**Probleem**
Het toevoegen van een nieuw merk vereist aanpassing van meerdere bestanden en een volledige drop.all van de database op dit moment.

**Verbetering**
Voeg een scraper toe die alle mekren van zalando haalt, om vervokgens op te slaan als brands.txt


**Afweging**
Dit kost nog meer tijd qua scraping, wat al veel tijd kost. Het maakt het verzamelen van de brands wel gelijk op 1 lijn met wat er op Zalando beschikbaar is, in plaats van 
dit handmatig te moeten checken.

**Voorbeeld**
Ik zou een extra scraper, een brand_scraper.py maken, die naar de merken-pagina van Zalando navigeert en met Selenium checkt hoe de merken geregistreerd worden in de CSS en ze uit de pagina haalt. 
dit wordt opgeslagen en wordt vervolgens voor de url scraper gebruikt om door alle brand pagina's heen te lopen, in plaats van brands.txt.

---

## 4. **Website pas bruikbaar na volledige scrape**

**Probleem**
De gebruiker moet wachten tot de hele scraping-pipeline klaar is voordat de website bruikbaar is.

**Verbetering**
Implementeer incrementele updates. Laad bijvoorbeeld weten waarvoor data al beschikbaar is, en markeer andere als “in progress”.

**Afweging**
Veel betere gebruikerservaring. Het vereist wel complexer databeheer, en ik zou dit heel voorzichtig aan moeten pakken. 

**Voorbeeld**
Ik zou eerst grotere merken verzamelen die veel mensen kennen, en dan steeds kleiner en kleinere merken scrapen. Zo is de app snel bruikbaar maar uiteindelijk toch all-ecompassing.


---
