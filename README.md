# ✈️ Travel-Price-Tracker

Recevoir des alertes à chaque fois qu'un bon plan voyage apparaît à petit prix.

Projet de fin de semestre, cours de Web Scraping, ESILV.

## Pourquoi ce projet
En tant qu'étudiante, je ne peux pas me permettre de payer un voyage au prix fort.
Les prix des vols et des séjours changent tous les jours, et il est impossible de
les surveiller à la main. J'ai donc décidé de construire un outil qui suit les
offres automatiquement et m'alerte dès qu'une bonne affaire apparaît, pour ne plus
manquer une occasion, notamment pour les fêtes de fin d'année.

## Objectifs
- [ ] Choisir une source de données qui autorise la collecte
- [ ] Extraire les offres (destination, prix, dates, lien) avec Requests et BeautifulSoup
- [ ] Utiliser Selenium pour les contenus chargés en JavaScript
- [ ] Vérifier automatiquement le robots.txt avant chaque requête (Protego)
- [ ] Stocker l'historique des offres dans une base de données
- [ ] Analyser les offres (destinations, prix moyens, évolution)
- [ ] Envoyer une alerte (email ou Telegram) quand une offre correspond à mes critères
- [ ] Créer un dashboard de visualisation

## Technologies
- **Langage :** Python
- **Scraping :** Requests, BeautifulSoup, Selenium (pages dynamiques)
- **Conformité :** Protego (lecture du robots.txt)
- **Données :** Pandas, SQLite
- **Automatisation :** schedule / GitHub Actions
- **Déploiement :** Docker

## Ma méthode de vérification
Avant de scraper un site, je vérifie systématiquement :

1. le fichier `robots.txt` (avec Protego), pour savoir quelles pages sont autorisées ;
2. les conditions d'utilisation (CGU) et les mentions légales du site ;
3. le code de réponse d'une première requête simple (200 = accessible, 403/429 = bloqué).

Je ne retiens un site que s'il passe ces trois vérifications.

## Difficultés rencontrées

### Opodo : scraping bloqué
Au départ, j'ai choisi de scraper le site Opodo pour suivre les prix des vols
Air Côte d'Ivoire.

- **Vérification du robots.txt :** les pages contenant des paramètres (`?`) sont
  interdites aux robots. J'ai donc retiré les paramètres de suivi de l'URL.
- **Test avec Requests :** le serveur a renvoyé une **erreur 403**. Le site utilise
  une protection anti-robots qui bloque les requêtes automatisées.


<img width="821" height="322" alt="Erreur 403 renvoyée par Opodo" src="https://github.com/user-attachments/assets/2fec22be-1b2f-4bd4-9fcf-6d2cd803537f" />

**Décision :** j'ai choisi de ne pas contourner cette protection (par exemple avec
Selenium), par respect des règles du site et du cadre légal.

### Evaneos : également bloqué
La requête renvoie aussi une **erreur 403**. De plus, ce site propose des devis
sur mesure, pas des prix publics qui évoluent : il ne convenait pas au projet.

### Fram : accessible, mais interdit
La requête renvoie un **code 200**, mais le robots.txt interdit les pages de
promotions, de vols, de dernière minute et de produits. Site écarté.

### Ce que j'en retiens
- Un code **200** signifie seulement que le serveur répond, pas que la collecte
  est autorisée (exemple : Fram).
- Une page autorisée par le robots.txt peut quand même être bloquée par une
  protection anti-robots (exemple : Opodo).
- Les grands sites de réservation protègent presque tous leurs prix.

## Site retenu : Voyages Pirates
Voyages Pirates publie chaque jour des bons plans voyage (vols, séjours) à prix réduits.

- **robots.txt :** l'ensemble du site est autorisé, à l'exception de la recherche
  (`/explore`, `/recherche`) (`ref=`, `clickout_id=`), que mon scraper ne suit pas. Le site fournit aussi
  un sitemap, utile pour repérer les nouvelles offres.
- **CGU :** elles encadrent les commentaires des membres mais n'interdisent pas la collecte automatisée.
- **Mentions légales :** aucune interdiction de collecte automatisée.
- **Requête de test :** code 200.

## Bonnes pratiques respectées
- **Vie privée (RGPD) :** le scraper collecte uniquement les offres (destination, prix, dates, lien), jamais les commentaires ou pseudos des utilisateurs.
- **Droit d'auteur :** les photos du site proviennent de banques d'images protégées. Le scraper ne télécharge aucune image.
- **Respect du serveur :** une pause entre chaque requête et une seule collecte par jour.
- **Transparence :** le scraper s'identifie avec un User-Agent *Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36**.

## Auteure
Grace Diagoné, étudiante en Computer Science and Data Science à l'ESILV
