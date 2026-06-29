# music-downloader

CLI para descargar canciones individuales o de una playlist desde **YouTube** y **YouTube Music** en formato MP3 (o cualquier formato de audio soportado por FFmpeg).

---

## Características

- Descarga canciones individuales por URL de video.
- Descarga playlists completas en paralelo con N workers configurables.
- Progreso en tiempo real con barra y resumen final (powered by `rich`).
- Jitter aleatorio entre descargas para evitar bloqueos por rate-limiting.
- Reintento automático ante fallos de red o fragmentos corruptos.
- Convierte a MP3 (192 kbps) u otro formato vía FFmpeg.

---

## Requisitos del sistema

### Python

- Python **3.10 o superior**.

### FFmpeg

`ffmpeg` es una dependencia del sistema necesaria para convertir el audio descargado. **No es un paquete Python** — debe instalarse por separado.

**Linux (Debian/Ubuntu/Parrot):**
```bash
sudo apt install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**  
Descargalo desde [ffmpeg.org](https://ffmpeg.org/download.html) y agregá el ejecutable al `PATH`.

Verificá la instalación:
```bash
ffmpeg -version
```

---

## Instalación

### Desde el repositorio (modo desarrollo)

```bash
git clone https://github.com/NiettoVale/python-tools.git
cd python-tools/01-music-dowloader

python -m venv .venv
source .venv/bin/activate
pip install -e .
```

Esto instala el comando `music-downloader` globalmente en el entorno activo.

### Dependencias Python instaladas automáticamente

| Paquete   | Versión mínima | Rol                                      |
|-----------|----------------|------------------------------------------|
| `typer`   | 0.9.0          | Interfaz de línea de comandos            |
| `yt-dlp`  | 2024.1.0       | Extracción y descarga desde YouTube      |
| `rich`    | 13.0.0         | Progreso, colores y tablas en la terminal|

---

## Uso

```
music-downloader [OPCIONES] URL
```

### Argumentos

| Argumento | Descripción                  |
|-----------|------------------------------|
| `URL`     | URL del video o de la playlist |

### Opciones

| Opción          | Valor por defecto | Descripción                          |
|-----------------|-------------------|--------------------------------------|
| `--output-dir`  | `./downloads`     | Directorio donde se guardan los archivos |
| `--workers`     | `3`               | Descargas simultáneas (solo playlists) |
| `--fmt`         | `mp3`             | Formato de audio de salida           |
| `--help`        |                   | Muestra la ayuda y sale              |

---

## Ejemplos

**Descargar una canción individual:**
```bash
music-downloader "https://www.youtube.com/watch?v=id"
```

**Descargar una playlist completa:**
```bash
music-downloader "https://www.youtube.com/playlist?list=PLxxxxxx"
```

**Cambiar directorio de salida y formato:**
```bash
music-downloader "https://www.youtube.com/watch?v=id" --output-dir ~/Música --fmt m4a
```

**Descargar una playlist con más workers para mayor velocidad:**
```bash
music-downloader "https://www.youtube.com/playlist?list=PLxxxxxx" --workers 5
```

> **Nota:** aumentar `--workers` puede provocar bloqueos temporales por rate-limiting de YouTube. El valor por defecto de 3 es conservador y estable.

---

## Estructura del proyecto

```
01-music-dowloader/
├── music_downloader/
│   ├── core/
│   │   ├── downloader.py   # Descarga individual y paralela de tracks
│   │   └── playlist.py     # Extracción de metadatos de playlists
│   ├── interface/
│   │   └── cli.py          # Punto de entrada Typer
│   └── utils/
│       └── helpers.py      # Clasificación de URLs y extracción de metadatos
├── pyproject.toml
├── README.md
└── LICENSE
```

---

## Formatos de audio soportados

Cualquier formato que soporte FFmpeg. Los más comunes:

`mp3` · `m4a` · `opus` · `flac` · `wav` · `ogg`

---

## Licencia

MIT — ver [LICENSE](LICENSE).
