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

│   └── import\_hbkNath.py

├── data/

│   ├── fichier\_compte.xhb

│   └── montant\_tot.html

├── Dockerfile

├── docker-compose.yml

├── requirements.txt

├── .dockerignore

└── README.md

```



Le dossier `app/` contient le code Python.



Le dossier `data/` contient les fichiers de données utilisés par l'application. Il est monté dans le conteneur et n'est pas intégré à l'image Docker.

