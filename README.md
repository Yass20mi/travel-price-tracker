# Travel-Price-Tracker
Recevoir des alertes à chaque fois que le prix du voyage baisse
## Pourquoi ce projet
En tant qu'étudiante, je ne peux pas me permettre de payer un voyage au prix fort. Les prix des vols et des hôtels changent tous les jours, et il est impossible de les surveiller à la main. J'ai donc décidé de construire un outil qui suit les prix automatiquement et m'alerte dès qu'une baisse intéressante apparaît, pourne plus manquer une bonne occasion, notamment pour les fêtes de fin d'année.

## Technologies
- **Langage :** Python
- **Scraping :** Requests, BeautifulSoup, Selenium (pages dynamiques)
- **Données :** Pandas, SQLite
- **Automatisation :** schedule / GitHub Actions
- **Déploiement :** Docker

## Difficultés rencontrées

### Opodo : scraping bloqué
Au départ, j'ai choisi de scraper le site Opodo pour suivre les prix des vols Air Côte d'Ivoire.

- **Vérification du robots.txt :** 
- **Test avec Requests :** le serveur a renvoyé une **erreur 403**. Le site utilise une protection anti-robots qui bloque les requêtes automatisées.

**Décision :** j'ai choisi de ne pas contourner cette protection par respect des règles du site et du cadre légal.

### Ce que j'en retiens
- Avant de scraper un site, je vérifie désormais systématiquement :
  1. le fichier `robots.txt` 
  2. le code de réponse d'une première requête simple (200 = accessible,
     403/429 = bloqué)
  3.Je cherche donc un site qui autorise la collecte de ses données.



<img width="821" height="322" alt="AdobeExpressPhotos_c0e628a295ad4045a3fa724ac03f0d39_CopyEdited" src="https://github.com/user-attachments/assets/2fec22be-1b2f-4bd4-9fcf-6d2cd803537f" />
