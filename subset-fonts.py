
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Optimisation des polices pour le Web
- Sous-ensemble Unicode éditorial
- Conservation des fonctionnalités OpenType
- Préservation et vérification des axes variables
- Génération WOFF2
- Nettoyage contrôlé des fichiers obsolètes
"""

import json
import shutil
import subprocess
import sys

from pathlib import Path

from fontTools.ttLib import TTFont


# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

SOURCE_DIR = Path("src/fonts/src")
OUTPUT_DIR = Path("public/fonts")

MANIFEST = OUTPUT_DIR / "subset-fonts-manifest.json"

FONT_EXTENSIONS = {".ttf", ".otf"}


# --------------------------------------------------
# 2. CARACTÈRES À CONSERVER
# --------------------------------------------------

UNICODES_LIST = ",".join([
    "U+0020-007E",
    "U+00A0-00FF",
    "U+0100-017F",
    "U+1E00-1EFF",
    "U+2000-200A",
    "U+2010-2026",
    "U+202F",
    "U+2030-2033",
    "U+2039-203A",
    "U+2044",
    "U+205F",
    "U+2116",
    "U+20AC",
    "U+2122",
    "U+2212",
])

# --------------------------------------------------
# 3. VÉRIFICATION DES AXES VARIABLES
# --------------------------------------------------

def get_variable_axes(font_path):

    with TTFont(font_path) as font:

        if "fvar" not in font:
            return None

        return tuple(
            (
                axis.axisTag,
                axis.minValue,
                axis.defaultValue,
                axis.maxValue
            )
            for axis in font["fvar"].axes
        )


def verify_font(source_path, output_path):

    source_axes = get_variable_axes(source_path)
    output_axes = get_variable_axes(output_path)

    if source_axes != output_axes:

        raise RuntimeError(
            f"Les axes variables ne correspondent pas : "
            f"{source_path.name}"
        )

    # Vérification de l'ouverture du fichier produit
    with TTFont(output_path) as font:

        if "cmap" not in font:
            raise RuntimeError(
                f"Table Unicode cmap absente : {output_path.name}"
            )

    return source_axes


# --------------------------------------------------
# 4. LECTURE DU MANIFESTE
# --------------------------------------------------

def read_manifest():

    if not MANIFEST.exists():
        return set()

    with MANIFEST.open("r", encoding="utf-8") as file:

        data = json.load(file)

    generated = data.get("generated", [])

    if not isinstance(generated, list):
        raise RuntimeError("Manifeste invalide.")

    for name in generated:

        if (
            not isinstance(name, str)
            or Path(name).name != name
            or not name.lower().endswith(".woff2")
        ):
            raise RuntimeError(
                "Nom de fichier invalide dans le manifeste."
            )

    return set(generated)


# --------------------------------------------------
# 5. OPTIMISATION DES POLICES
# --------------------------------------------------

def subset_fonts():

    # Vérification de FontTools
    pyftsubset = shutil.which("pyftsubset")

    if pyftsubset is None:
        raise RuntimeError(
            "pyftsubset est introuvable. "
            "Vérifiez l'installation de FontTools."
        )

    if not SOURCE_DIR.is_dir():

        raise FileNotFoundError(
            f"Dossier source introuvable : {SOURCE_DIR}"
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Lecture des anciennes générations
    previous_files = read_manifest()

    # Liste triée des polices sources
    source_files = sorted(
        [
            path for path in SOURCE_DIR.iterdir()
            if path.is_file()
            and path.suffix.lower() in FONT_EXTENSIONS
        ],
        key=lambda path: path.name.casefold()
    )

    if not source_files:

        raise RuntimeError(
            f"Aucune police trouvée dans {SOURCE_DIR}"
        )

    # Détection des collisions de noms
    output_names = [
        path.stem + ".woff2"
        for path in source_files
    ]

    normalized_names = [
        name.casefold() for name in output_names
    ]

    if len(normalized_names) != len(set(normalized_names)):

        raise RuntimeError(
            "Deux polices produisent le même nom de fichier WOFF2."
        )

    generated_files = set()

    print(
        f"\nOptimisation de {len(source_files)} police(s)...\n"
    )

    # Traitement de chaque police
    for source_path in source_files:

        output_name = source_path.stem + ".woff2"

        output_path = OUTPUT_DIR / output_name

        temp_path = OUTPUT_DIR / (
            "." + source_path.stem + ".tmp.woff2"
        )

        print(f"Traitement : {source_path.name}")

        try:

            original_size = source_path.stat().st_size

            # Vérification de la police source
            source_axes = get_variable_axes(source_path)

            font_type = (
                "VARIABLE"
                if source_axes is not None
                else "STATIQUE"
            )

            print(f"  Type : {font_type}")

            # Commande FontTools
            command = [

                pyftsubset,

                str(source_path),

                f"--unicodes={UNICODES_LIST}",

                "--layout-features=*",

                "--glyph-names",

                "--notdef-outline",

                "--name-IDs=*",

                "--flavor=woff2",

                f"--output-file={temp_path}"

            ]

            # Exécution du sous-ensemble
            subprocess.run(
                command,
                check=True
            )

            # Vérification du résultat
            if not temp_path.is_file():
                raise RuntimeError(
                    "Le fichier WOFF2 n'a pas été créé."
                )

            if temp_path.stat().st_size == 0:
                raise RuntimeError(
                    "Le fichier WOFF2 est vide."
                )

            verify_font(source_path, temp_path)

            # Remplacement de l'ancienne version
            temp_path.replace(output_path)

            generated_files.add(output_name)

            optimized_size = output_path.stat().st_size

            reduction = (
                100 * (1 - optimized_size / original_size)
            )

            print(f"  Succès : {output_name}")
            print(f"  Original : {original_size:,} octets")
            print(f"  Optimisé : {optimized_size:,} octets")
            print(f"  Réduction : {reduction:.1f} %\n")

        except Exception:

            if temp_path.exists():
                temp_path.unlink()

            raise

    # --------------------------------------------------
    # 6. NETTOYAGE DES FICHIERS OBSOLÈTES
    # --------------------------------------------------

    obsolete_files = previous_files - generated_files

    for name in sorted(obsolete_files):

        obsolete_path = OUTPUT_DIR / name

        if obsolete_path.is_file():

            obsolete_path.unlink()

            print(f"Fichier obsolète supprimé : {name}")

    # --------------------------------------------------
    # 7. MISE À JOUR DU MANIFESTE
    # --------------------------------------------------

    temp_manifest = OUTPUT_DIR / ".manifest.tmp"

    with temp_manifest.open("w", encoding="utf-8") as file:

        json.dump(
            {
                "generated": sorted(generated_files)
            },
            file,
            indent=2,
            ensure_ascii=False
        )

        file.write("\n")

    temp_manifest.replace(MANIFEST)

    print("\nOptimisation terminée.")
    print(f"{len(generated_files)} police(s) générée(s).")


# --------------------------------------------------
# 8. EXÉCUTION
# --------------------------------------------------

if __name__ == "__main__":

    try:
        subset_fonts()

    except Exception as error:

        print(f"\nERREUR : {error}", file=sys.stderr)

        sys.exit(1)
