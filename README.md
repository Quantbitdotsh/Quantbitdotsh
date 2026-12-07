![QUANTBIT — private communication for the quantum era](assets/quantbit-profile-banner.png)

## Building private communication, without accounts.

I build **QUANTBIT**, an open-source messenger project focused on peer-to-peer communication, native interfaces, and clear security boundaries. The work spans Android, Windows desktop, and a Next.js product experience.

**Website:** [quantbit.sh](https://quantbit.sh)

### Technology in use

![Kotlin](https://img.shields.io/badge/Kotlin-0D1117?style=flat&logo=kotlin&logoColor=7F52FF)
![TypeScript](https://img.shields.io/badge/TypeScript-0D1117?style=flat&logo=typescript&logoColor=3178C6)
![Next.js](https://img.shields.io/badge/Next.js-0D1117?style=flat&logo=nextdotjs&logoColor=white)

`Jetpack Compose` · `Compose Multiplatform` · `Nostr` · `NIP-44 v2` · `NIP-17` · `Bluetooth LE` · `Windows DPAPI`

### Selected work

| Project | What is public | Validation boundary |
| --- | --- | --- |
| [**QUANTBIT Android**](https://github.com/Quantbitdotsh/quantbit-android) | Independent native Android foundation with the owner-supplied brand, `sh.quantbit` application ID, Compose, and Android Bluetooth permissions. | Debug build, lint, installation, and emulator launch are verified. Keystore, private messaging, BLE transport, and the final workspace are still in progress. |
| [**QUANTBIT Desktop**](https://github.com/Quantbitdotsh/quantbit-desktop) | Native Windows workspace with DPAPI-protected identity, NIP-44/NIP-17 private messaging, offline outbox, recipient receipts, and an unsigned installer. | Two native clients tested over a loopback staging relay. No public-relay deployment, Windows BLE, or persistent conversation history. |

**Download:** [Legacy Android pilot](https://github.com/Quantbitdotsh/quantbit-android-legacy/releases) · [Windows 0.2.0 pilot](https://github.com/Quantbitdotsh/quantbit-desktop/releases/tag/v0.2.0-pilot)

### Engineering in practice

- **Native, usable interfaces:** accessible controls, responsive conversation layouts, and complete reduced-motion paths.
- **Protocol-aware presentation:** relay acceptance is not presented as recipient delivery; unused transport layers are not shown as active.
- **Verifiable releases:** synthetic test fixtures, runtime licence audits, installer checks, and public validation notes.
- **Honest provenance:** independently written work is distinguished from legacy repositories, whose upstream licences and modification notices remain preserved.

The current desktop suite has **61 passing JVM/Compose tests** and **55 audited runtime dependencies**. Desktop is an unsigned staging pilot; Android is an in-progress foundation. Neither is presented as a production release or an independent security audit.

### Public GitHub activity

This dated snapshot is generated from the official GitHub API, not manually entered numbers. A repository-local workflow refreshes it daily without a third-party statistics service.

![Public GitHub statistics and languages](assets/github-stats.svg)

---

**Explore:** [Android source](https://github.com/Quantbitdotsh/quantbit-android) · [Desktop source](https://github.com/Quantbitdotsh/quantbit-desktop) · [quantbit.sh](https://quantbit.sh)
