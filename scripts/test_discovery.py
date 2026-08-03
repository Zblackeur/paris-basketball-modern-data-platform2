"""
Test du scanner de fichiers
"""

from ingestion.utils.discover_files import discover_files

df = discover_files("data/raw")

print()

print("="*70)

print("FICHIERS DETECTES")

print("="*70)

print(df)

print()

print(f"Nombre de fichiers : {len(df)}")