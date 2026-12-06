#!/usr/bin/env python3
"""
Sous-échantillonnage des polices en WOFF2 pour la typographie soignée en français.

- Conserve les caractères de la liste Unicode.
- Demande la conservation de toutes les fonctionnalités OpenType.
- Supprime le hinting.
- Conserve les métadonnées de nom.
- Détecte et vérifie automatiquement tous les axes variables.
- Vérifie les principales tables de variation.
- Signale les fonctionnalités OpenType écartées par le sous-ensemble,
  sans interrompre le traitement pour cette seule raison.
- Inventorie les références aux lookups GSUB et GPOS.
- Interrompt le traitement si une vérification essentielle échoue.
"""

from pathlib import Path
import shutil
import subprocess
import sys

from fontTools.ttLib import TTFont


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

SOURCE_DIR = Path("src/fonts/src")
OUTPUT_DIR = Path("public/fonts")

FONT_EXTENSIONS = {".ttf", ".otf"}

# Liste Unicode commune au projet.
UNICODES_LIST = ",".join([
    # ASCII, chiffres et alphabet
    "U+0020-007E",

    # Espaces et devises
    "U+00A0",
    "U+2000-200A",
    "U+202F",
    "U+205F",
    "U+00A2-00A5",
    "U+20AC",

    # Lettres accentuées et ligatures
    "U+00C0-00FF",
    "U+0152-0153",
    "U+0178",
    "U+1E9E",

    # Signes diacritiques combinatoires
    "U+0300-036F",

    # Ponctuation et symboles
    "U+00A1",
    "U+00BF",
    "U+00AB",
    "U+00BB",
    "U+2039-203A",
    "U+2010-2026",
    "U+2032-2033",
    "U+2020-2021",
    "U+00A7",
    "U+00AA-00BE",
    "U+00D7",
    "U+00B7",
    "U+2116",
    "U+2030",
    "U+2122",
    "U+2212",
])

# Tables associées aux polices variables.
# cvar est exclue car elle concerne le hinting,
# volontairement supprimé par --no-hinting.
VARIATION_TABLES = {
    "fvar",
    "avar",
    "gvar",
    "HVAR",
    "VVAR",
    "MVAR",
    "CFF2",
    "STAT",
}


# --------------------------------------------------
# OUTILS DE VÉRIFICATION
# --------------------------------------------------

def rounded(value):
    """Normalise les nombres flottants pour les comparaisons."""
    return round(float(value), 6)


def get_variable_axes(font):
    """Retourne tous les axes et toutes les instances définis dans fvar."""

    if "fvar" not in font:
        return None

    fvar = font["fvar"]

    axes = []

    for axis in fvar.axes:
        axes.append({
            "tag": axis.axisTag,
            "min": rounded(axis.minValue),
            "default": rounded(axis.defaultValue),
            "max": rounded(axis.maxValue),
            "flags": axis.flags,
            "nameID": axis.axisNameID,
        })

    instances = []

    for instance in fvar.instances:
        instances.append({
            "subfamilyNameID": instance.subfamilyNameID,
            "postscriptNameID": getattr(
                instance, "postscriptNameID", 0
            ),
            "flags": instance.flags,
            "coordinates": {
                tag: rounded(value)
                for tag, value in sorted(
                    instance.coordinates.items()
                )
            },
        })

    return {
        "axes": axes,
        "instances": instances,
    }


def get_layout_features(font):
    """Inventorie les fonctionnalités GSUB et GPOS et leurs lookups."""

    result = {}

    for table_tag in ("GSUB", "GPOS"):
        if table_tag not in font:
            result[table_tag] = {}
            continue

        layout = font[table_tag].table
        feature_list = getattr(layout, "FeatureList", None)

        if feature_list is None:
            result[table_tag] = {}
            continue

        features = {}

        for record in feature_list.FeatureRecord:
            tag = record.FeatureTag
            feature = record.Feature

            if tag not in features:
                features[tag] = set()

            features[tag].update(feature.LookupListIndex)

        result[table_tag] = {
            tag: {
                "lookup_indices": sorted(indices),
                "lookup_count": len(indices),
            }
            for tag, indices in sorted(features.items())
        }

    return result


def verify_font(source_path, output_path):
    """Vérifie le fichier produit par rapport à la source."""

    with TTFont(source_path) as source, TTFont(output_path) as output:

        if output.flavor != "woff2":
            raise RuntimeError(
                f"{output_path.name} n'est pas un fichier WOFF2."
            )

        if "cmap" not in output:
            raise RuntimeError(
                f"Table cmap absente : {output_path.name}"
            )

        # Vérification des axes et des instances variables.
        source_axes = get_variable_axes(source)
        output_axes = get_variable_axes(output)

        if source_axes != output_axes:
            raise RuntimeError(
                f"Axes ou instances variables modifiés : "
                f"{source_path.name}"
            )

        if source_axes:
            # Vérifie que les noms des axes restent accessibles.
            for axis in source["fvar"].axes:
                name_id = axis.axisNameID

                source_name = source["name"].getDebugName(name_id)
                output_name = output["name"].getDebugName(name_id)

                if source_name and not output_name:
                    raise RuntimeError(
                        f"Nom d'axe manquant (nameID {name_id}) : "
                        f"{source_path.name}"
                    )

        # Vérification de la présence des tables de variation.
        for tag in VARIATION_TABLES:
            if tag in source and tag not in output:
                raise RuntimeError(
                    f"Table de variation {tag} perdue : "
                    f"{source_path.name}"
                )

        # Inventaire des fonctionnalités OpenType.
        source_features = get_layout_features(source)
        output_features = get_layout_features(output)

        for table_tag in ("GSUB", "GPOS"):

            source_tags = set(source_features[table_tag])
            output_tags = set(output_features[table_tag])

            # Les fonctionnalités absentes sont signalées, mais ne
            # provoquent pas d'échec : elles peuvent ne concerner aucun
            # des glyphes conservés dans le sous-ensemble Unicode.
            missing_features = source_tags - output_tags

            if missing_features:
                print(
                    f"INFO : {table_tag} — fonctionnalités "
                    f"non retenues dans le sous-ensemble : "
                    f"{', '.join(sorted(missing_features))}"
                )

            unexpected_features = output_tags - source_tags

            if unexpected_features:
                raise RuntimeError(
                    f"Fonctionnalités {table_tag} inattendues : "
                    f"{', '.join(sorted(unexpected_features))}"
                )

            # Inventaire du nombre de références aux lookups.
            # Les indices eux-mêmes ne sont pas comparés : FontTools
            # peut réorganiser les lookups pendant le sous-échantillonnage.
            lookup_references = sum(
                feature["lookup_count"]
                for feature in output_features[table_tag].values()
            )

            print(
                f"  {table_tag} : {len(output_tags)} fonctionnalités, "
                f"{lookup_references} références aux lookups"
            )

        print(f"Vérification réussie : {output_path.name}")

        if source_axes:
            print(
                "  Axes variables :",
                ", ".join(
                    axis["tag"] for axis in source_axes["axes"]
                )
            )


# --------------------------------------------------
# SOUS-ÉCHANTILLONNAGE
# --------------------------------------------------

def subset_font(source_path, output_path, pyftsubset):

    temp_path = output_path.with_name(
        output_path.stem + ".tmp" + output_path.suffix
    )

    command = [
        pyftsubset,
        str(source_path),
        f"--unicodes={UNICODES_LIST}",
        "--layout-features=*",
        "--no-hinting",
        "--no-glyph-names",
        "--name-IDs=*",
        "--notdef-glyph",
        "--no-notdef-outline",
        "--flavor=woff2",
        f"--output-file={temp_path}",
    ]

    try:
        print(f"\nTraitement : {source_path}", flush=True)

        subprocess.run(command, check=True)

        if not temp_path.exists() or temp_path.stat().st_size == 0:
            raise RuntimeError("Le fichier WOFF2 produit est vide.")

        # Vérifier avant de remplacer le fichier final.
        verify_font(source_path, temp_path)

        temp_path.replace(output_path)

        size_kb = output_path.stat().st_size / 1024

        print(f"  Fichier créé : {output_path}")
        print(f"  Taille : {size_kb:.1f} Ko")

    finally:
        if temp_path.exists():
            temp_path.unlink()


# --------------------------------------------------
# EXÉCUTION
# --------------------------------------------------

def main():

    if not SOURCE_DIR.exists():
        raise FileNotFoundError(
            f"Dossier source introuvable : {SOURCE_DIR}"
        )

    pyftsubset = shutil.which("pyftsubset")

    if not pyftsubset:
        raise RuntimeError(
            "pyftsubset est introuvable. "
            "FontTools doit être installé dans l'environnement."
        )

    sources = sorted(
        path for path in SOURCE_DIR.rglob("*")
        if path.is_file()
        and path.suffix.lower() in FONT_EXTENSIONS
    )

    if not sources:
        raise RuntimeError(
            f"Aucune police TTF ou OTF trouvée dans {SOURCE_DIR}"
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Détecter les noms de sortie en double.
    output_paths = {}

    for source_path in sources:
        relative_path = source_path.relative_to(SOURCE_DIR)
        output_path = (
            OUTPUT_DIR / relative_path
        ).with_suffix(".woff2")

        key = str(output_path).lower()

        if key in output_paths:
            raise RuntimeError(
                "Collision entre deux fichiers sources : "
                f"{output_paths[key]} et {source_path}"
            )

        output_paths[key] = source_path

    print(f"{len(sources)} police(s) à traiter.")

    for source_path in sources:
        relative_path = source_path.relative_to(SOURCE_DIR)
        output_path = (
            OUTPUT_DIR / relative_path
        ).with_suffix(".woff2")

        output_path.parent.mkdir(parents=True, exist_ok=True)

        subset_font(
            source_path,
            output_path,
            pyftsubset
        )

    print("\nTous les fichiers ont été traités et vérifiés.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"\nERREUR : {error}", file=sys.stderr)
        sys.exit(1)
