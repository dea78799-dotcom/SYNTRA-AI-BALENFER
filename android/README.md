# Android client — planned integration

The Android client is intentionally separated from the backend and web client.

Recommended first implementation:
- Kotlin + Android Studio.
- One chat screen with message list, mode selector, input and send action.
- Use HTTPS for deployed API.
- Keep API base URL configurable per build variant.
- Do not embed provider API keys in the APK.
- Add authentication before storing personal chat history.

API:
- `GET /health`
- `POST /api/v1/chat`
- JSON request: `{"message":"Xin chào","mode":"general"}`
- JSON response: `{"reply":"...","provider":"demo","demo":true}`

Android build files are not included in v0.1.0 because a tested Android SDK/Gradle environment is not available in this initial scaffold. The API contract is ready for the Android client.
