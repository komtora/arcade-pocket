# Projet Nath – Arcade Pocket

## 1. Présentation

**Arcade Pocket** est une application web développée en Python avec Flask.

Elle permet de consulter le solde d'un compte HomeBank à partir d'un fichier d'export au format XML (`.xhb`).

L'application :
- Lit automatiquement le fichier HomeBank le plus récemment modifié.
- Calcule le solde du compte à partir du solde initial et des opérations.
- Affiche le résultat dans une interface web.

Le fichier HomeBank est stocké à l'extérieur de l'image Docker, dans un répertoire dédié (`/data`).

Plusieurs fichiers `.xhb` peuvent être présents : l'application sélectionne automatiquement le plus récent.

## 2. Technologies utilisées

- Python 3.12
- Flask
- Gunicorn
- Docker / Docker Compose
- Git / GitHub
- GitHub Container Registry (GHCR)

## 3. Architecture du projet

```text
projet_thunes_nath/
├── app/
│   └── import_hbkNath.py
├── templates/
│   └── montant_tot.html
├── data/
│   └── (fichiers HomeBank .xhb)
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
└── .gitignore
```

Les fichiers personnels HomeBank ne sont pas intégrés à l'image Docker ni versionnés dans Git.

## 4. Fonctionnement

L'application :
1. Recherche les fichiers `.xhb` présents dans `/data`.
2. Sélectionne celui dont la date de modification est la plus récente.
3. Lit les données XML du compte.
4. Calcule le solde.
5. Affiche le montant dans une page HTML.

Si aucun fichier `.xhb` n'est présent, une erreur est journalisée côté serveur.

## 5. Construction de l'image Docker

L'image est construite à partir de Python 3.12 Alpine.

```bash
docker compose build
```

## 6. Image publiée

L'image est disponible sur GitHub Container Registry :

```text
ghcr.io/komtora/arcade-pocket:1.2
```

## 7. Installation avec Docker

Créer un répertoire de données :

```bash
sudo mkdir -p /opt/arcade-pocket/data
```

Déposer un ou plusieurs fichiers `.xhb` dans ce répertoire.

Télécharger l'image :

```bash
sudo docker pull ghcr.io/komtora/arcade-pocket:1.2
```

Lancer le conteneur :

```bash
sudo docker run -d \
  --name arcade-pocket \
  --restart unless-stopped \
  -p 5022:5022 \
  -v /opt/arcade-pocket/data:/data:ro \
  ghcr.io/komtora/arcade-pocket:1.2
```

L'application est accessible à l'adresse :

```text
http://localhost:5022
```

## 8. Mise à jour des données

Pour actualiser le solde :
- Déposer un nouveau fichier `.xhb` dans le répertoire `/opt/arcade-pocket/data`.
- L'application sélectionne automatiquement le fichier le plus récemment modifié.
- Recharger la page dans le navigateur.

Aucune reconstruction de l'image ni aucun redémarrage du conteneur ne sont nécessaires.

## 9. Mise à jour de l'application

Télécharger la nouvelle version :

```bash
sudo docker pull ghcr.io/komtora/arcade-pocket:1.2
```

Arrêter et supprimer l'ancien conteneur :

```bash
sudo docker stop arcade-pocket
sudo docker rm arcade-pocket
```

Relancer le conteneur avec la nouvelle image :

```bash
sudo docker run -d \
  --name arcade-pocket \
  --restart unless-stopped \
  -p 5022:5022 \
  -v /opt/arcade-pocket/data:/data:ro \
  ghcr.io/komtora/arcade-pocket:1.2
```

Les données HomeBank restent conservées sur l'hôte.

## 10. Versions

- **1.0** : première version de l'application.
- **1.1** : intégration du modèle HTML dans Flask.
- **1.2** : sélection automatique du fichier HomeBank le plus récemment modifié.
