#!/usr/bin/env python3

from typing import Any

import yt_dlp


def get_playlist_entries(url: str) -> list[dict[str, Any]]:
    """Extrae los metadatos de todos los tracks de una playlist de YouTube.

    Realiza una extracción plana (sin descarga) para obtener id, título,
    duración y URL de cada track disponible en la playlist.

    Args:
        url: URL de la playlist de YouTube Music o YouTube.

    Returns:
        Lista de dicts con las claves 'id', 'title', 'duration' y 'url'.
        Retorna lista vacía si la playlist no tiene entries disponibles.
    """
    with yt_dlp.YoutubeDL({"extract_flat": True, "quiet": True}) as ydl:
        songs = []
        info = ydl.extract_info(url, download=False)
        entries = info.get("entries", [])

        for entry in entries:
            if entry is not None:
                songs.append(
                    {
                        "id": entry["id"],
                        "title": entry["title"],
                        "duration": entry["duration"],
                        "url": entry["url"],
                    }
                )

        return songs
