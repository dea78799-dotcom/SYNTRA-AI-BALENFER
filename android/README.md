# Android client — v0.5.0 preview

The Android client is a small native Kotlin app that uses the same FastAPI contract as the web client. It is a prototype, not a production app.

## Implemented
- Native Android Activity and a compact Vietnamese chat screen.
- Modes mapped to API values: `general`, `coding`, and `study`.
- `POST /api/v1/chat` with a 4,000-character client-side limit.
- Receives and reuses the API's UUID `session_id` while the app process remains active.
- New-chat action clears the in-memory session.
- Network requests run on a single background executor with connection/read timeouts.
- HTTPS-only API URL validation; cleartext HTTP traffic is disabled.
- Response body is capped at 64 KiB and parsed as JSON.
- No chat history, credentials, or session identifiers are written to disk.
- No provider API key is embedded in the APK.

## Build and test
The repository CI builds the debug APK and runs local Kotlin unit tests using JDK 17, Android SDK 35, and Gradle 8.9.

From the `android` directory, with Android SDK and Gradle installed:

```bash
gradle --no-daemon :app:testDebugUnitTest :app:assembleDebug
```

The debug APK is created at:

`android/app/build/outputs/apk/debug/app-debug.apk`

GitHub Actions uploads the debug APK as the artifact `SYNTRA-AI-BALENFER-android-debug` after a successful build. Artifacts are temporary CI outputs, not Play Store releases.

## Configure the backend URL
The default API URL is the reserved placeholder `https://api.example.invalid`. The app intentionally refuses to send requests until a real HTTPS API host is configured.

Pass the API base URL at build time:

```bash
gradle --no-daemon -PSYNTRA_API_BASE_URL=https://your-approved-api-host :app:assembleDebug
```

Do not include a path such as `/api/v1/chat`; the app adds that endpoint itself. The URL is public configuration, not a secret. Never put provider credentials in this value, the Android app, or the repository.

The FastAPI backend is not publicly hosted yet. A debug APK built with the placeholder can open, but chat requests will show that backend configuration is required.

## API contract
- `GET /health`
- `POST /api/v1/chat`
- Request: `{"message":"Xin chào","mode":"general"}`
- Subsequent request: `{"message":"Tiếp tục","mode":"general","session_id":"<uuid>"}`
- Response: `{"reply":"...","provider":"demo","demo":true,"session_id":"<uuid>"}`

The session UUID is a correlation identifier, not authentication. The current API does not persist chat history.

## Security and release boundary
- HTTPS only; no cleartext HTTP.
- No API secrets in the APK.
- No account system, uploads, payment, or persistent history.
- The only active provider is DemoProvider; no real AI model is connected.
- Do not use the debug APK for public release. A release build, signing-key management, accessibility review, privacy/legal review, adult project-supervisor review, and real-device testing are still required.
