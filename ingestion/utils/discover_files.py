"""
===========================================================
Module : discover_files.py

Objectif
---------
Scanner automatiquement le dossier contenant les données
brutes (RAW) et récupérer leurs métadonnées.

Pourquoi ?
----------
Avant toute ingestion, une plateforme Data doit connaître
les fichiers disponibles.

Cette étape permet de :

✔ détecter les nouveaux fichiers
✔ contrôler leur taille
✔ connaître leur type
✔ préparer leur ingestion

Auteur : Cedric Zambo
Projet : Paris Basketball Modern Data Platform
===========================================================
"""

from pathlib import Path
from datetime import datetime
import hashlib
import pandas as pd

SUPPORTED_EXTENSIONS = [".csv", ".json"]


def calculate_md5(file_path):
    """
    Calcule le hash MD5 d'un fichier.

    Pourquoi ?

    Permet de savoir si un fichier
    a déjà été chargé auparavant.
    """

    hash_md5 = hashlib.md5()

    with open(file_path, "rb") as f:

        for chunk in iter(lambda: f.read(4096), b""):

            hash_md5.update(chunk)

    return hash_md5.hexdigest()


def discover_files(folder_path):

    """
    Explore récursivement un dossier.

    Pour chaque fichier CSV ou JSON,
    retourne ses métadonnées.
    """

    files = []

    folder = Path(folder_path)

    for file in folder.rglob("*"):

        if file.suffix.lower() in SUPPORTED_EXTENSIONS:

            files.append({

                "file_name": file.name,

                "extension": file.suffix,

                "size_mb": round(file.stat().st_size / 1024 / 1024,2),

                "created_at": datetime.fromtimestamp(
                    file.stat().st_ctime
                ),

                "updated_at": datetime.fromtimestamp(
                    file.stat().st_mtime
                ),

                "md5": calculate_md5(file),

                "path": str(file)

            })

    return pd.DataFrame(files)