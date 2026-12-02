# Projet Nath – Arcade Pocket

## 1. Présentation

Arcade Pocket est une application web développée en Python avec Flask.

Elle permet de consulter le solde d'un compte HomeBank à partir d'un fichier d'export au format XML (`.xhb`).

L'application :
- Lit le fichier HomeBank.
- Calcule le solde à partir du solde initial et des opérations enregistrées.
- Affiche le montant calculé dans une interface HTML.

L'application est exécutée dans un conteneur afin de faciliter son déploiement et son exploitation.

Le code Python et le modèle HTML sont intégrés à l'image. Les données HomeBank restent externes à l'application.

## 2. Technologies utilisées

- **Python 3.12** : langage de programmation.
- **Flask** : framework web.
- **Jinja2** : moteur de templates utilisé pour générer la page HTML.
- **Gunicorn** : serveur WSGI utilisé pour exécuter l'application.
- **Docker** : conteneurisation de l'application.
- **Docker Compose** : configuration et orchestration du déploiement.
- **Alpine Linux** : image de base légère.

## 3. Prérequis

Pour déployer le projet, il faut disposer de :

- Docker Engine ou Podman.
- Le plugin Docker Compose si Docker Compose est utilisé.
- Le fichier de données HomeBank au format `.xhb`.

Le port TCP `5022` doit être disponible sur la machine hôte.

## 4. Organisation du projet

```text
projet_thunes_nath/
├── app/
│   └── import_hbkNath.py
├── templates/
│   └── montant_tot.html
├── data/
│   └── Compte_******.xhb
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

Le dossier `app/` contient le code Python.

Le dossier `templates/` contient le modèle HTML utilisé par Flask. Ce fichier est intégré à l'image Docker.

Le dossier `data/` contient les fichiers de données HomeBank. Il est monté dans le conteneur et n'est pas intégré à l'image Docker.

Cette organisation permet de séparer le code applicatif des données personnelles.

## 5. Déploiement en production

L'image de l'application est publiée sur **GitHub Container Registry (GHCR)**.

Elle peut être utilisée avec différents moteurs de conteneurs compatibles OCI, notamment Docker et Podman.

Il n'est donc pas nécessaire de récupérer le code source ni de reconstruire l'image pour effectuer un déploiement.

### 5.1 Prérequis

- Docker ou Podman installé.
- Le port TCP `5022` disponible.
- Le fichier de données HomeBank au format `.xhb`.

### 5.2 Préparation des données

Créer un répertoire destiné à accueillir les fichiers de données :

```bash
mkdir -p /opt/arcade-pocket/data
```

Déposer dans ce répertoire le fichier HomeBank attendu par l'application :

```text
Compte_*****.xhb
```

Ce fichier n'est pas intégré à l'image et doit être fourni séparément.

Le modèle HTML est directement intégré à l'application et