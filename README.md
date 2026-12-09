# Travel-Price-Tracker
Recevoir des alertes à chaque fois que le prix du voyage baisse
## Pourquoi ce projet
En tant qu'étudiante, je ne peux pas me permettre de payer un voyage au prix fort.
Les prix des vols et des hôtels changent tous les jours, et il est impossible de
les surveiller à la main. J'ai donc décidé de construire un outil qui suit les
prix automatiquement et m'alerte dès qu'une baisse intéressante apparaît, pour
ne plus manquer une bonne occasion, notamment pour les fêtes de fin d'année.

## Technologies
- **Langage :** Python
- **Scraping :** Requests, BeautifulSoup, Selenium (pages dynamiques)
- **Données :** Pandas, SQLite
- **Automatisation :** schedule / GitHub Actions
- **Déploiement :** Docker

## Difficultés rencontrées
- Opodo renvoie une erreur 403 (protection anti-robots) : les sites de réservation
  de vols bloquent le scraping. J'ai donc choisi de passer par une API officielle
  pour les prix des vols.
