# Stack: Flutter

## Detection

`pubspec.yaml` with `flutter:` under `dependencies` and a `lib/` folder.

## Key locations

- Entry: `lib/main.dart`
- Dependencies: `pubspec.yaml`, `pubspec.lock`
- Android: `android/app/src/main/AndroidManifest.xml`, `android/app/src/main/res/xml/network_security_config.xml`, `android/app/build.gradle`
- iOS: `ios/Runner/Info.plist`
- Env config: `--dart-define`, `.env` with `flutter_dotenv`

## Typical findings

- Tokens stored in `SharedPreferences`.
- API keys or secrets in Dart code or in a `.env` bundled as an asset.
- `android:usesCleartextTraffic="true"` or `NSAllowsArbitraryLoads` true.
- `badCertificateCallback = (...) => true` (accepts every certificate).
- `FutureBuilder`/`StreamBuilder` with no `hasError` or empty-data branch.
- The `!` operator on API data.
- `print()` with tokens or user data.
- Release builds without obfuscation.

## Built-in features for permanent fixes

- **Tokens:** `flutter_secure_storage` (Keychain/Keystore).
- **Secrets:** never bundle secrets. Call APIs through your own backend. Non-secret values via `--dart-define`.
- **Obfuscation:** `flutter build apk --obfuscate --split-debug-info=<dir>`.
- **Network:** `network_security_config.xml` without cleartext, certificate pinning when needed.
- **State:** `ConnectionState.waiting`, `hasError`, and empty-data branches in builders, or `AsyncValue.when` (Riverpod).
- **Logging:** `debugPrint` or a leveled logger, no sensitive data in release.
