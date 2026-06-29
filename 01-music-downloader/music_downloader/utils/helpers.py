#!/usr/bin/env python3
import re
from typing import Any

import yt_dlp


def classify_url(url: str) -> dict[str, Any]:
    """Evalúa una URL y determina si es un video individual, una playlist o una URL inválida.
    Retorna un diccionario con el 'type' y el 'id' extraído.

    Args:
        url (str): URL a validar

    Returns:
        dict[str, Any]: Diccionario con el tipo identificado y el id correspondiente
    """
    pattern_video = r"^(?:https?:\/\/)?(?:www\.|music\.)?youtu(?:be\.com\/watch\?v=|\.be\/)([\w-]{11})"
    pattern_playlist = (
        r"^(?:https?:\/\/)?(?:www\.|music\.)?youtube\.com\/playlist\?list=([\w-]+)"
    )

    # Match con una playlist
    match_playlist = re.search(pattern_playlist, url)

    if match_playlist:
        return {"valid": True, "type": "playlist", "id": match_playlist.group(1)}

    # Match con un video
    match_video = re.search(pattern_video, url)

    if match_video:
        return {"valid": True, "type": "video", "id": match_video.group(1)}

    return {"valid": False, "type": "Unknown", "id": None}


def get_entry_info(url: str) -> dict[str, Any]:
    """Extrae los metadatos de un solo video/canción de YouTube."""
    with yt_dlp.YoutubeDL(
        {
            "quiet": True,
            "extract_flat": False,
        }
    ) as ydl:
        info = ydl.extract_info(url, download=False)
        return {
            "id": info["id"],
            "title": info.get("title"),
            "duration": info.get("duration"),
            "url": info.get("original_url"),
        }
