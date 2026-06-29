# Music Downloader

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![yt-dlp](https://img.shields.io/badge/yt--dlp-2024%2B-red)
![License](https://img.shields.io/badge/Licencia-MIT-green)
![Status](https://img.shields.io/badge/Estado-Estable-brightgreen)

CLI para descargar canciones individuales o playlists completas desde **YouTube** y **YouTube Music**, con soporte para múltiples formatos de audio y descarga paralela.

---

## Características principales

- **Descarga de playlists completas** a partir de cualquier URL de YouTube o YouTube Music
- **Descargas en paralelo** con workers configurables mediante `ThreadPoolExecutor`
- **Rate limiting inteligente** con jitter aleatorio entre descargas para evitar bloqueos
- **UI interactiva en terminal** con barra de progreso en tiempo real y tabla de resumen final
- **Clasificación automática de URL**: detecta si es un video individual o una playlist
- **Reintentos automáticos** ante fallos de red o fragmentos corruptos (`retries: 10`)
- **Multi-formato**: exporta a `mp3`, `m4a`, `opus`, `flac`, `wav`, `ogg` o cualquier codec soportado por FFmpeg

---

## Requisitos del sistema

### Lenguaje
- **Python 3.10** o superior

### Sistema operativo
- **ffmpeg** — necesario para la conversión de audio. No es un paquete Python, debe instalarse por separado.

```bash
# Linux (Debian/Ubuntu/Parrot)
sudo apt install ffmpeg

# macOS
brew install ffmpeg
```

> **Windows:** descargalo desde [ffmpeg.org](https://ffmpeg.org/download.html) y agregá el ejecutable al `PATH`.

Verificá la instalación:
```bash
ffmpeg -version
```

---

## Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/NiettoVale/python-tools.git
cd python-tools/01-music-downloader

# 2. Crear y activar el entorno virtual
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows

# 3. Instalar el paquete y sus dependencias
pip install -e .
```

Una vez instalado, el comando `music-downloader` queda disponible en el entorno activo.

---

## Guía de uso

```bash
music-downloader [OPCIONES] URL
```

| Opción         | Default       | Descripción                             |
|----------------|---------------|-----------------------------------------|
| `--output-dir` | `./downloads` | Directorio donde se guardan los archivos |
| `--workers`    | `3`           | Descargas simultáneas (solo playlists)  |
| `--fmt`        | `mp3`         | Formato de audio de salida              |

**Descargar una canción individual:**
```bash
music-downloader "https://www.youtube.com/watch?v=VIDEO_ID"
```

**Descargar una playlist completa:**
```bash
music-downloader "https://www.youtube.com/playlist?list=PLAYLIST_ID"
```

**Cambiar carpeta de salida y formato:**
```bash
music-downloader "https://www.youtube.com/watch?v=VIDEO_ID" --output-dir ~/Música --fmt m4a
```

**Aumentar workers para mayor velocidad:**
```bash
music-downloader "https://www.youtube.com/playlist?list=PLAYLIST_ID" --workers 5
```

> **Nota:** aumentar `--workers` puede provocar bloqueos temporales por rate-limiting de YouTube. El valor por defecto (3) es conservador y estable.

---

## Estructura del proyecto

```text
01-music-downloader/
├── music_downloader/
│   ├── core/
│   │   ├── downloader.py       # Descarga individual y paralela + rich UI
│   │   └── playlist.py         # Extracción de metadatos de playlist
│   ├── interface/
│   │   └── cli.py              # Punto de entrada CLI (Typer)
│   └── utils/
│       └── helpers.py          # Clasificación de URL y extracción de info de video
├── pyproject.toml
├── LICENSE
└── README.md
```

---

## Tecnologías utilizadas

| Librería  | Versión mínima | Rol en el sistema                                      |
|-----------|----------------|--------------------------------------------------------|
| `yt-dlp`  | 2024.1.0       | Motor de extracción y descarga de audio desde YouTube  |
| `typer`   | 0.9.0          | Framework declarativo para construir la interfaz CLI   |
| `rich`    | 13.0.0         | Renderizado de UI en terminal (progress bar, paneles)  |
| `ffmpeg`  | —              | Conversión y extracción de audio desde el stream de video |

---

## Licencia

Distribuido bajo la licencia **MIT** — ver [LICENSE](LICENSE).
