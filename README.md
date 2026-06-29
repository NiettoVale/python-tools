# Python Tools

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/Licencia-MIT-green)
![Status](https://img.shields.io/badge/Estado-En%20desarrollo-yellow)

Colección de herramientas CLI construidas en Python para resolver problemas del día a día y automatizar procesos repetitivos. Cada herramienta vive en su propia carpeta con su propio entorno, dependencias y documentación.

---

## Herramientas disponibles

| # | Herramienta | Descripción |
|---|-------------|-------------|
| 01 | [Music Downloader](./01-music-downloader/README.md) | Descarga canciones y playlists de YouTube en MP3 u otros formatos de audio |

---

## Estructura del repositorio

```text
python-tools/
├── 01-music-downloader/    # CLI para descargar música desde YouTube
└── README.md
```

Cada herramienta es un proyecto independiente con su propio `pyproject.toml`, entorno virtual y dependencias. No hay acoplamiento entre ellas.

--- 

## Cómo usar este repositorio

Para utilizar cualquiera de las herramientas:
1. Navegá a la carpeta del proyecto correspondiente (ej. `cd 01-music-downloader`).
2. Seguí las instrucciones de instalación específicas en el `README.md` de esa carpeta.

---

## Licencia

Distribuido bajo la licencia **MIT**.
