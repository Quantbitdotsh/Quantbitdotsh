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
| [**QUANTBIT Android**](https://github.com/Quantbitdotsh/quantbit-android) | Native Android client with the Prism Lattice interface, inherited Bluetooth LE mesh and relay transports, direct messages, and message anatomy. | Source-preview pilot validated on an emulator. Physical BLE, production signing, and unresolved upstream checks are documented rather than hidden. |
| [**QUANTBIT Desktop**](https://github.com/Quantbitdotsh/quantbit-desktop) | Native Windows workspace with DPAPI-protected identity, NIP-44/NIP-17 private messaging, offline outbox, recipient receipts, and an unsigned installer. | Two native clients tested over a loopback staging relay. No public-relay deployment, Windows BLE, or persistent conversation history. |

**Download:** [Android pilot releases](https://github.com/Quantbitdotsh/quantbit-android/releases) · [Windows 0.2.0 pilot](https://github.com/Quantbitdotsh/quantbit-desktop/releases/tag/v0.2.0-pilot)

### Engineering in practice

- **Native, usable interfaces:** accessible controls, responsive conversation layouts, and complete reduced-motion paths.
- **Protocol-aware presentation:** relay acceptance is not presented as recipient delivery; unused transport layers are not shown as active.
- **Verifiable releases:** synthetic test fixtures, runtime licence audits, installer checks, and public validation notes.
- **Honest provenance:** QUANTBIT is derived from bitchat. Upstream GPL-3.0 licences and modification notices remain part of the Android and desktop projects.

The current desktop suite has **61 passing JVM/Compose tests** and **55 audited runtime dependencies**. Android validation is explicitly emulator-scoped; its remaining upstream failures are documented. These are pilot releases, not claims of production readiness or an independent security audit.

### Public GitHub activity

The cards below use public GitHub data, not manually entered numbers.

![Public GitHub statistics](https://github-readme-stats.vercel.app/api?username=Quantbitdotsh&show_icons=true&theme=github_dark&hide_border=true&rank_icon=github)

![Languages in public repositories](https://github-readme-stats.vercel.app/api/top-langs/?username=Quantbitdotsh&layout=compact&theme=github_dark&hide_border=true)

---

**Explore:** [Android source](https://github.com/Quantbitdotsh/quantbit-android) · [Desktop source](https://github.com/Quantbitdotsh/quantbit-desktop) · [quantbit.sh](https://quantbit.sh)
