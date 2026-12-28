# SideStore mit Login-Fix (inoffiziell)

Privater Build des offiziellen [SideStore](https://github.com/SideStore/SideStore), Stand `a6cb0e7b`, nur mit den Änderungen, die das Anmelden bei Apple seit dem 25. Dezember 2026 braucht. Nicht vom SideStore-Team. Sobald SideStore selbst eine korrigierte Version hat, bitte die nehmen.

Geändert ist:

- **-20970:** SideStore nennt Apple beim Anmelden seinen eigenen App-Namen ([SideSign PR #15](https://github.com/SideStore/SideSign/pull/15), unverändert als `sidesign-pr15-20970.patch`).
- **503:** `<macOS;` wird als `<Mac OS X;` geschickt.
- **-29004:** Ohne eigene Seriennummer in den Einstellungen wird `C02000000000` benutzt, wie in [Issue #1862](https://github.com/SideStore/SideStore/issues/1862).

Gebaut wird die IPA nur von `.github/workflows/login-fix.yml`, die Prüfsumme liegt daneben. Lizenz: AGPL-3.0 wie das Original.
