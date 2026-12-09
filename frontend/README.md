# Contact App

Application Flutter de gestion de contacts avec une API FastAPI et une base SQLite. Les instructions d’installation, les routes de l’API et les limites actuelles de l’authentification sont dans le [guide](../AUTHENTICATION_GUIDE.md).

## Prérequis

- Flutter et Dart compatibles avec le SDK Dart `>=3.0.0 <4.0.0` déclaré dans `pubspec.yaml`.
- Python 3 et `pip`.

## Lancer le projet

Démarrez d’abord le backend depuis `backend/` :

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

Puis, depuis `frontend/`, récupérez les dépendances et lancez Flutter :

```powershell
flutter pub get
flutter run
```

L’adresse de l’API se règle dans `lib/services/api_service.dart`. Par défaut, l’application utilise `localhost:8000` sur le Web et `10.0.2.2:8000` sur les autres plateformes. Cette dernière adresse vise l’émulateur Android ; adaptez-la pour iOS, Windows ou un appareil physique.

## Organisation

- `lib/screens/` : écrans de connexion, inscription et gestion des contacts.
- `lib/services/api_service.dart` : appels HTTP au backend.
- `lib/services/auth_service.dart` : session locale via `shared_preferences`.
- `lib/models/` : modèles utilisateur et contact.
