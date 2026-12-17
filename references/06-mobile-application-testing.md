# Reference 06 — Mobile Application Testing

## 1. Mobile Application Architectures
1. **Native Applications:** Built specifically for a single platform (iOS/Android) using platform SDKs and native languages; installed directly on the device with full hardware access.
2. **Mobile Web Applications:** Built with HTML5, CSS3, and JavaScript and accessed through the device's web browser without app-store installation.
3. **Hybrid Applications:** Combine a native wrapper/container with embedded web views (HTML5/JS) or cross-platform runtimes, installed from app stores while sharing web/cross-platform UI layers.

## 2. Mobile Testing Taxonomy
- **Hardware / Device Testing:** Factory testing, certificate/carrier compliance testing, sensors, battery, memory, storage, camera, GPS, biometrics.
- **Software Testing:** Application functional testing, UI/layout across screen densities, Content testing, Security/permissions, and Performance testing.

## 3. Mobile Performance & Edge-Case Checks
- **Multi-Tasking & Background Behavior:** Verify how the app behaves when backgrounded, resumed, or competing for CPU/RAM alongside other active apps.
- **Interrupts:** Incoming calls, SMS, push notifications, low-battery warnings, OS permission prompts, and screen rotation.
- **Network Volatility:** Offline mode, transitions between Wi-Fi / 5G / 4G / 3G / flaky connections, timeouts, and retry idempotency.

## 4. Mobile Test Environments
| Environment | Definition & Trade-Offs |
| :--- | :--- |
| **Emulator** | Faithfully imitates the target hardware/OS instruction behavior (e.g., Android Emulator); strong for automated CI regression but slower and misses subtle hardware/battery quirks. |
| **Simulator** | Models/approximates OS behavior without emulating underlying hardware (e.g., iOS Simulator); fast for early UI/logic checks, cannot replace hardware verification. |
| **Physical Real Devices** | Essential for final release validation: real touch latency, GPU/thermal throttling, camera/GPS, carrier networks, and battery drain. |
| **Cloud Device Farms** | Browser-accessible pools of real physical devices across OS versions and screen sizes (scalable cross-device CI matrix). |
