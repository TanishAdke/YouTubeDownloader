# YouTubeDownloader

An early desktop YouTube downloader built with **Python**, **CustomTkinter**, and **yt-dlp**, featuring a dark-mode GUI, download progress bar, folder picker, and threaded downloads.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![yt-dlp](https://img.shields.io/badge/Powered%20by-yt--dlp-FF0000?style=flat-square&logo=youtube&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-2ea043?style=flat-square)

---

## Features

- Dark-mode CustomTkinter interface
- URL validation & cleaning
- Real-time download progress indicator
- Background threading so the UI stays responsive
- Custom download folder selection

## Running from Source

```bash
pip install customtkinter yt-dlp
python 1.py
```

> **Note:** Prebuilt executable artifacts from an early build are present in this repository (`build/`, `dist/`, `YouTube Downloader 1.0.exe`). For best compatibility with YouTube changes, running from source with an up-to-date `yt-dlp` is recommended.

## License

Licensed under the [MIT License](LICENSE).
