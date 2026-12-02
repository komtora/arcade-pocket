# Arcade Pocket

## 1. Présentation

Arcade Pocket est une application web développée en Python avec Flask.

Elle permet de consulter le solde d'un compte HomeBank à partir d'un fichier d'export au format XML (`.xhb`).

L'application :
- Lit le fichier HomeBank.
- Calcule le solde du compte.
- Affiche le résultat dans une interface web.

L'application est distribuée sous forme d'image Docker afin de simplifier son déploiement.

Le code Python et le modèle HTML sont intégrés dans l'image. Le fichier de données HomeBank reste externe afin de ne pas être intégré à l'image ni publié sur GitHub.

## 2. Technologies utilisées

- Python 3.12
- Flask
- Gunicorn
- Jinja2
- Docker
- Podman (compatible avec les images OCI)
- Git et GitHub
- GitHub Container Registry (GHCR)

## 3. Prérequis

Pour déployer Arcade Pocket, il faut disposer de :

- Un serveur Linux.
- Docker ou Podman installé.
- Un accès à Internet pour récupérer l'image.
- Le port TCP `5022` disponible.
- Un fichier de données HomeBank au format `.xhb`.

Les exemples ci-dessous utilisent Docker. Les commandes Podman sont également indiquées.

## 4. Structure du projet

```text
arcade-pocket/
├── app/
│   └── import_hbkNath.py
├── templates/
│   └── montant_tot.html
├── data/
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

Le répertoire `data/` est destiné aux données personnelles. Son contenu n'est pas publié sur GitHub.

## 5. Installation et déploiement

### 5.1 Prérequis

- Docker ou Podman installé.
- Le port TCP `5022` disponible.
- Le fichier de données HomeBank au format `.xhb`.

### 5.2 Préparation des données

Créer un répertoire destiné à accueillir les fichiers de données :

```bash
sudo mkdir -p /opt/arcade-pocket/data
```

Donner les droits d'accès à l'utilisateur qui effectuera le déploiement :

```bash
sudo chown -R "$USER":"$(id -gn)" /opt/arcade-pocket
```

Déposer dans ce répertoire le fichier HomeBank attendu par l'application.

Exemple de nom de fichier :

```text
xxxxx.xhb
```

Ce fichier n'est pas intégré à l'image et doit être fourni séparément.

**Important :** dans la version publiée `1.1`, l'application attend précisément le fichier `/data/Compte_Nathan.xhb`. Le fichier fourni doit donc porter ce nom pour fonctionner avec cette image. Si un autre nom est utilisé, le code et l'image doivent être adaptés en conséquence.

Le modèle HTML est directement intégré à l'application.

### 5.3 Récupération de l'image

L'image est publiée sur GitHub Container Registry (GHCR).

Avec Docker :

```bash
docker pull ghcr.io/komtora/arcade-pocket:1.1
```

Avec Podman :

```bash
podman pull ghcr.io/komtora/arcade-pocket:1.1
```

### 5.4 Lancement du conteneur

Avec Docker :

```bash
docker run -d \
  --name arcade-pocket \
  --restart=unless-stopped \
  -p 5022:5022 \
  -v /opt/arcade-pocket/data:/data:ro \
  ghcr.io/komtora/arcade-pocket:1.1
```

Avec Podman :

```bash
podman run -d \
  --name arcade-pocket \
  -p 5022:5022 \
  -v /opt/arcade-pocket/data:/data:ro \
  ghcr.io/komtora/arcade-pocket:1.1
```

**Explication des paramètres :**

- `-d` : lance le conteneur en arrière-plan.
- `--name` : attribue un nom au conteneur.
- `--restart=unless-stopped` : redémarre automatiquement le conteneur Docker, sauf arrêt volontaire.
- `-p 5022:5022` : expose le port 5022 du conteneur sur le serveur.
- `-v /opt/arcade-pocket/data:/data:ro` : monte le répertoire de données dans le conteneur en lecture seule.
- `ghcr.io/komtora/arcade-pocket:1.1` : image utilisée pour le déploiement.

Avec Podman en mode rootless, la gestion du redémarrage automatique peut nécessiter une configuration complémentaire avec systemd/Quadlet.

### 5.5 Vérification du fonctionnement

Vérifier que le conteneur est démarré.

Avec Docker :

```bash
docker ps
```

Avec Podman :

```bash
podman ps
```

Pour consulter les journaux :

```bash
docker logs arcade-pocket
```

Ou avec Podman :

```bash
podman logs arcade-pocket
```

Accéder à l'application depuis un navigateur :

```text
http://ADRESSE_DU_SERVEUR:5022
```

Remplacer `ADRESSE_DU_SERVEUR` par l'adresse IP ou le nom DNS du serveur.

Le solde du compte HomeBank doit alors s'afficher.

### 5.6 Mise à jour de l'application

Pour mettre à jour l'application lorsqu'une nouvelle version est publiée, récupérer la nouvelle image puis recréer le conteneur.

Exemple avec Docker :

Récupérer la nouvelle image :

```bash
docker pull ghcr.io/komtora/arcade-pocket:1.1
```

Arrêter et supprimer l'ancien conteneur :

```bash
docker stop arcade-pocket
docker rm arcade-pocket
```

Relancer le conteneur :

```bash
docker run -d \
  --name arcade-pocket \
  --restart=unless-stopped \
  -p 5022:5022 \
  -v /opt/arcade-pocket/data:/data:ro \
  ghcr.io/komtora/arcade-pocket:1.1
```

Les données HomeBank restent conservées dans `/opt/arcade-pocket/data`. Il n'est donc pas nécessaire de les recopier lors d'une mise à jour de l'application.

## 6. Gestion des données

Les données personnelles HomeBank sont conservées sur le serveur, en dehors du conteneur.

Le montage du répertoire `/data` est effectué en lecture seule (`:ro`).

Cela permet :
- De conserver les données indépendamment du cycle de vie du conteneur.
- De modifier le fichier HomeBank sans reconstruire l'image.
- De ne pas exposer les données personnelles dans le dépôt GitHub.
- De limiter les possibilités de modification des données par l'application.

## 7. Dépôt et image

**Dépôt GitHub :**

https://github.com/komtora/arcade-pocket

**Registre d'images :**

https://github.com/komtora/arcade-pocket/pkgs/container/arcade-pocket

**Image publiée :**

```text
ghcr.io/komtora/arcade-pocket:1.1
```
