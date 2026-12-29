<p align="center"><img src="../assets/monitor.png" width="112" alt="ZellijMonitor"></p>

# ZellijMonitor

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · **Türkçe**

## Genel bakış

ZellijMonitor, simüle edilmiş ajan telemetrisini inceler: araç çağrıları, sonuçlar, p95 gecikme, token kullanımı ve tahmini maliyet. Olayları ajan, araç ve sonuca göre filtreleyin. Veriler ve fiyatlar örnektir; canlı SDK, gerçek araç çalıştırma veya üretim izleme yoktur.

**Python 3.12 · Streamlit · SQLite**

![ZellijMonitor — Proje görünümü](../assets/desktop-light.png)

## Başlatma ve deneme

- [Tarayıcı demosunu aç](https://abdelbarakh.github.io/ZellijMonitor/app/)
- [Tam teknik dokümantasyon](../README.md)

**Python 3.12 · macOS / Linux / Windows**

Depo kök dizininde:

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell alternative: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```


## Lisans

[MIT](../LICENSE)

---

Bu yerelleştirilmiş giriş, İngilizce teknik dokümantasyonu tamamlar. Kurulum, mimari, testler, güvenlik sınırları ve güncel değişiklikler için İngilizce belge esas alınır.

[İngilizce dokümantasyon](../README.md)
