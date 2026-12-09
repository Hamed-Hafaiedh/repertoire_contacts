# Guide d’installation et d’utilisation

Cette application de gestion de contacts comprend une API FastAPI dans `backend/` et une application Flutter dans `frontend/`.

## Fonctionnalités actuelles

- Création de compte et connexion par adresse email et mot de passe.
- Mots de passe hachés avec `bcrypt` avant leur enregistrement.
- Session conservée localement avec `shared_preferences`.
- Ajout, consultation, recherche, modification et suppression des contacts.
- Contacts associés à un `user_id`.
- Base SQLite située dans `backend/contacts.db` lorsque le serveur est lancé depuis le dossier `backend`.

La session Flutter est locale : l’API ne délivre pas de jeton et les routes de gestion des contacts ne vérifient pas l’authentification. Le `user_id` est transmis par l’application dans les requêtes. La protection d’accès côté serveur n’est donc pas implémentée.

## Démarrer le backend

Depuis un terminal, placez-vous dans `backend/`, créez et activez un environnement virtuel, puis installez les dépendances :

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

Le serveur écoute sur `http://localhost:8000`. La documentation interactive de l’API est disponible à `http://localhost:8000/docs`.

Une autre option est `python start_server.py`, qui lance Uvicorn avec le rechargement automatique.

## Démarrer l’application Flutter

Dans un autre terminal :

```powershell
cd frontend
flutter pub get
flutter run
```

Dans `frontend/lib/services/api_service.dart`, l’adresse de l’API est actuellement configurée ainsi :

- Flutter Web : `http://localhost:8000`
- Autres plateformes : le code utilise `http://10.0.2.2:8000`, une adresse adaptée à l’émulateur Android. Pour iOS, Windows ou un appareil physique, adaptez `baseUrl` à l’adresse joignable du serveur.

Au démarrage, l’application consulte la session locale et ouvre l’accueil ou l’écran de connexion. Après inscription ou connexion, les données de l’utilisateur sont enregistrées dans `shared_preferences`. La déconnexion efface ces données locales.

## Authentification

### Inscription

`POST /auth/register`

```json
{
  "nom": "Doe",
  "prenom": "Jean",
  "email": "jean@example.com",
  "mot_de_passe": "secret123"
}
```

L’adresse email est normalisée en minuscules et validée. Le mot de passe doit contenir au moins 6 caractères. En cas de succès, l’API renvoie l’utilisateur (`id`, `nom`, `prenom`, `email`) sans son mot de passe. L’application connecte ensuite automatiquement ce compte.

### Connexion

`POST /auth/login`

```json
{
  "email": "jean@example.com",
  "mot_de_passe": "secret123"
}
```

Une adresse email ou un mot de passe incorrect entraîne une réponse `401`.

## Routes des contacts

Les contacts sont filtrés par identifiant utilisateur transmis dans l’URL ou dans le corps de la requête. Les réponses de création et de modification contiennent `id`, `nom`, `prenom`, `telephone` et `user_id`.

| Méthode | Route | Action |
| --- | --- | --- |
| `POST` | `/personnes` | Ajouter un contact |
| `GET` | `/personnes/{user_id}` | Lister les contacts d’un utilisateur |
| `GET` | `/personnes/search/{user_id}/{query}` | Rechercher par nom, prénom ou téléphone |
| `GET` | `/personnes/detail/{user_id}/{person_id}` | Consulter un contact |
| `PUT` | `/personnes/{user_id}/{person_id}` | Modifier un contact |
| `DELETE` | `/personnes/{user_id}/{person_id}` | Supprimer un contact |

Exemple de corps pour ajouter ou modifier un contact :

```json
{
  "nom": "Martin",
  "prenom": "Alex",
  "telephone": "+33123456789",
  "user_id": 1
}
```

Le numéro de téléphone doit être unique parmi les contacts d’un même utilisateur. Les routes de modification et de suppression renvoient `404` si le contact n’existe pas pour cet utilisateur ; un doublon de numéro renvoie `400`.

## Base de données

SQLAlchemy crée les tables manquantes au démarrage. Le projet ne contient pas de script de migration de schéma. Si vous utilisez une ancienne base dont la structure diffère, sauvegardez-la avant toute modification et prévoyez une migration ou une nouvelle base : supprimer `contacts.db` efface les comptes et les contacts qu’elle contient.
