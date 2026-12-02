\# Projet Nath – Arcade Pocket



\## 1. Présentation



Arcade Pocket est une application web développée en Python avec Flask.



Elle permet de consulter le solde d'un compte HomeBank à partir d'un fichier d'export au format XML (`.xhb`).



L'application :

\- Lit le fichier HomeBank.

\- Calcule le solde à partir du solde initial et des opérations enregistrées.

\- Affiche le montant calculé dans une interface HTML.



L'application est exécutée dans un conteneur afin de faciliter son déploiement et son exploitation.



\## 2. Technologies utilisées



\- \*\*Python 3.12\*\* : langage de programmation.

\- \*\*Flask\*\* : framework web.

\- \*\*Gunicorn\*\* : serveur WSGI utilisé pour exécuter l'application.

\- \*\*Docker\*\* : conteneurisation de l'application.

\- \*\*Docker Compose\*\* : configuration et orchestration du déploiement.

\- \*\*Alpine Linux\*\* : image de base légère.



\## 3. Prérequis



Pour déployer le projet, il faut disposer de :



\- Docker Engine.

\- Le plugin Docker Compose.

\- Les fichiers de données HomeBank et HTML.



Le port TCP `5022` doit être disponible sur la machine hôte.



\## 4. Organisation du projet



```text

projet\_thunes\_nath/

├── app/
│   └── import_hbkNath.py
├── templates/
│   └── montant_tot.html
├── data/
│   └── Compte_Nathan.xhb
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

```



Le dossier `app/` contient le code Python.



Le dossier `data/` contient les fichiers de données utilisés par l'application. Il est monté dans le conteneur et n'est pas intégré à l'image Docker.

## 5. Déploiement en production

L'image de l'application est publiée sur **GitHub Container Registry (GHCR)**.

Elle peut être utilisée avec différents moteurs de conteneurs compatibles OCI, notamment Docker et Podman. Il n'est donc pas nécessaire de récupérer le code source ni de reconstruire l'image pour effectuer un déploiement.

### 5.1 Prérequis

- Docker ou Podman installé.
- Le port TCP `5022` disponible.
- Les fichiers de données HomeBank (`.xhb`) et HTML.

### 5.2 Préparation des données

Créer un répertoire destiné à accueillir les fichiers de données :

```bash
mkdir -p /opt/arcade-pocket/data
```

Déposer dans ce répertoire les deux fichiers attendus par l'application :

- `toto.xhb`
- `montant_tot.html`

Ces fichiers ne sont pas intégrés à l'image et doivent être fournis séparément.

### 5.3 Récupération de l'image

Avec Docker :

```bash
docker pull ghcr.io/komtora/arcade-pocket:1.0
```

Avec Podman :

```bash
podman pull ghcr.io/komtora/arcade-pocket:1.0
```

### 5.4 Démarrage du conteneur

Avec Docker :

```bash
docker run -d \
  --name arcade-pocket \
  --restart=unless-stopped \
  -p 5022:5022 \
  -v /opt/arcade-pocket/data:/data:ro \
  ghcr.io/komtora/arcade-pocket:1.0
```

Avec Podman :

```bash
podman run -d \
  --name arcade-pocket \
  --restart=unless-stopped \
  -p 5022:5022 \
  -v /opt/arcade-pocket/data:/data:ro \
  ghcr.io/komtora/arcade-pocket:1.0
```

Le répertoire de données de la machine hôte est monté en lecture seule dans le conteneur.

Les fichiers peuvent être modifiés directement sur le serveur sans reconstruire l'image ni redémarrer le conteneur.

**Remarque :** les droits d'accès au répertoire de données peuvent nécessiter une adaptation selon la configuration de Docker ou Podman, notamment en mode rootless.

### 5.5 Vérification du fonctionnement

Avec Docker :

```bash
docker ps
docker logs arcade-pocket
```

Avec Podman :

```bash
podman ps
podman logs arcade-pocket
```

Accéder ensuite à l'application depuis un navigateur :

```text
http://ADRESSE_DU_SERVEUR:5022
```

### 5.6 Mise à jour de l'application

Lorsqu'une nouvelle version de l'image est publiée, il suffit de la récupérer puis de remplacer le conteneur existant.

Exemple avec la version `1.1`.

Avec Docker :

```bash
docker pull ghcr.io/komtora/arcade-pocket:1.1
docker stop arcade-pocket
docker rm arcade-pocket
```

Avec Podman :

```bash
podman pull ghcr.io/komtora/arcade-pocket:1.1
podman stop arcade-pocket
podman rm arcade-pocket
```

Relancer ensuite le conteneur avec le nouveau tag d'image en conservant le même montage de données.

Les fichiers HomeBank et HTML restent sur le serveur et ne sont pas supprimés lors du remplacement du conteneur.

