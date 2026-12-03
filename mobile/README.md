# ServeSync app (Flutter)

The ServeSync client for iOS, Android and the web. It talks to the ServeSync
REST API in `../backend`. Setup, features, configuration and the demo accounts
are described in the [README at the repository root](../README.md).

```bash
flutter pub get
flutter run -d chrome                                                   # uses the hosted API
flutter run -d chrome --dart-define=API_BASE_URL=http://127.0.0.1:8000  # uses a local API
flutter analyze
flutter test
```

| Folder | Contents |
| :--- | :--- |
| `lib/main.dart` | App entry point |
| `lib/services/` | `api_client.dart` (every REST call) and `app_state.dart` (app state, cloud sync, offline demo data) |
| `lib/screens/` | One folder per screen: `auth`, `shell`, `floor_plan`, `pos`, `kds`, `inventory`, `shifts`, `manage`, `ai` |
| `lib/models/` | Data classes used by the screens |
| `lib/theme/` | The four colour themes |
| `test/` | API client tests and widget tests for the Manage screens |
