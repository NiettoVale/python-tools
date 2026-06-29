#!/usr/bin/env python3
import os
import random
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any

import yt_dlp
import yt_dlp.utils
from music_downloader.core.playlist import get_playlist_entries
from rich.console import Console
from rich.panel import Panel
from rich.progress import (
    BarColumn,
    MofNCompleteColumn,
    Progress,
    SpinnerColumn,
    TextColumn,
    TimeElapsedColumn,
)
from rich.table import Table

console = Console()


def download_track(
    entry: dict[str, Any], output_dir: str, fmt: str
) -> tuple[bool, str]:
    """Descarga una canción individual desde YouTube."""

    time.sleep(random.uniform(3, 5))

    try:
        ydl_opts = {
            "no_warnings": True,
            "quiet": True,
            "format": "bestaudio/best",
            "retries": 10,
            "fragment_retries": 10,
            "skip_unavailable_fragments": True,
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": fmt,
                    "preferredquality": "192",
                }
            ],
            "postprocessor_args": ["-vn"],
            "outtmpl": f"{output_dir}/%(title)s.%(ext)s",
            "prefer_ffmpeg": True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([entry["url"]])

        return (True, entry["title"])
    except yt_dlp.utils.DownloadError as e:
        console.print(
            f"[bold red]\\[!][/bold red] Error en "
            f"'[yellow]{entry['title']}[/yellow]': {e}"
        )
        return (False, entry["title"])


def download_playlist(url: str, output_dir: str, fmt: str, max_workers: int) -> None:
    """Descarga todas las canciones de una lista de reproducción en paralelo."""
    playlist = get_playlist_entries(url)
    total = len(playlist)
    success_downloads = 0
    error_downloads = 0
    output_dir = os.path.expanduser(output_dir)
    os.makedirs(output_dir, exist_ok=True)

    console.print(
        Panel(
            f"[bold cyan]Descargando [white]{total}[/white] canciones "
            f"· formato [white]{fmt}[/white] · {max_workers} hilos[/bold cyan]",
            expand=False,
        )
    )

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        MofNCompleteColumn(),
        TimeElapsedColumn(),
        console=console,
        transient=False,
    ) as progress:
        task = progress.add_task("[cyan]Progreso", total=total)

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {
                executor.submit(download_track, song, output_dir, fmt): song
                for song in playlist
            }

            for future in as_completed(futures):
                success, title = future.result()
                progress.advance(task)

                if success:
                    progress.console.print(
                        f"[bold green]\\[+][/bold green] [green]{title}[/green]"
                    )
                    success_downloads += 1
                else:
                    error_downloads += 1

    summary = Table(show_header=False, box=None, padding=(0, 2))
    summary.add_column(style="bold")
    summary.add_column(justify="right")
    summary.add_row("[green]Descargadas", f"[green]{success_downloads}")
    summary.add_row("[red]Fallidas", f"[red]{error_downloads}")

    console.print(Panel(summary, title="[bold]Resumen[/bold]", expand=False))
