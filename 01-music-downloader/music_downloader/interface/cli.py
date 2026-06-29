#!/usr/bin/env python3

import sys

import typer
from music_downloader.core import download_playlist, download_track
from music_downloader.utils import classify_url, get_entry_info

app = typer.Typer()


@app.command()
def main(
    url: str,
    output_dir: str = typer.Option("./downloads", help="Directorio de destino"),
    workers: int = typer.Option(3, help="Descargas simultáneas"),
    fmt: str = typer.Option("mp3", help="Formato de audio"),
):
    """Descarga una canción o playlist de YouTube a partir de una URL.

    Clasifica la URL recibida para determinar si corresponde a un video
    individual o a una playlist, y lanza la descarga correspondiente.
    Termina con código de salida 1 si la URL no es reconocida.
    """
    url = url.strip(" '\"\n")
    url_classified = classify_url(url)

    if url_classified["type"] == "playlist":
        download_playlist(url, output_dir, fmt, workers)
    elif url_classified["type"] == "video":
        entry = get_entry_info(url)
        download_track(entry, output_dir, fmt)
    else:
        typer.echo(typer.style(f"\n[!] La URL ({url}) no es valida.", fg=typer.colors.RED, bold=True))
        sys.exit(1)


if __name__ == "__main__":
    app()
