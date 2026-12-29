<p align="center"><img src="../assets/monitor.png" width="112" alt="ZellijMonitor"></p>

# ZellijMonitor

[English](../README.md) · [العربية](README_ar.md) · **Deutsch** · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Überblick

ZellijMonitor untersucht simulierte Agententelemetrie: Tool-Aufrufe, Ergebnisse, p95-Latenz, Token und geschätzte Kosten. Filtern Sie Ereignisse nach Agent, Werkzeug und Ergebnis. Die Daten und Preise sind illustrativ; kein Live-SDK, keine echten Tool-Ausführungen oder Produktionsüberwachung.

**Python 3.12 · Streamlit · SQLite**

![ZellijMonitor — Projektübersicht](../assets/desktop-light.png)

## Starten und ausprobieren

- [Browser-Demo öffnen](https://abdelbarakh.github.io/ZellijMonitor/app/)
- [Vollständige technische Dokumentation](../README.md)

**Python 3.12 · macOS / Linux / Windows**

Im Stammverzeichnis des Repositorys:

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell alternative: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```


## Lizenz

[MIT](../LICENSE)

---

Diese lokalisierte Einführung ergänzt die vollständige englische Dokumentation. Installationsschritte, Architektur, Tests, Sicherheitsgrenzen und aktuelle Änderungen sind dort maßgeblich.

[Englische Dokumentation](../README.md)
