---
title: "Exporter un site Astro (SSG) vers Adobe InDesign avec Pandoc"
excerpt: "Comment intégrer Pandoc dans une chaîne éditoriale Astro pour convertir des articles Markdown ou HTML en fichiers ICML exploitables dans InDesign."
category: "Design Web"
date: 2026-12-17
author:
  name: "André Vincent"
  role: "Typographie et édition numérique"
cover:
  src: "./astro-vers-indesign.jpg"
  alt: "Illustration de style gravure montrant la conversion d’un texte structuré en Markdown vers une grille typographique InDesign."
  creditName: "Illustration générée par IA"
featured: false
draft: false
---

Publier simultanément sur le Web et sur papier reste un défi classique de l’édition contemporaine. Avec un générateur de sites statiques comme **Astro**, les textes sont rédigés en Markdown ou en MDX, structurés par des schémas stricts et enrichis automatiquement au moment de la compilation. Mais lorsqu’il s’agit de basculer ces mêmes contenus vers **Adobe InDesign** pour concevoir un livre, une revue ou un cahier imprimé, le copier-coller manuel devient vite ingérable.

C’est ici qu’intervient **Pandoc**, le convertisseur universel de documents. Bien utilisé, il permet de transformer les fichiers d’un projet Astro en fichiers directement exploitables par InDesign, sans perdre la hiérarchie éditoriale ni les notes de bas de page.

## Deux portes d’entrée dans un projet Astro

Un site Astro offre deux sources distinctes pour alimenter Pandoc, chacune répondant à un besoin précis :

1. **Les fichiers sources Markdown (`.md`) :** situés dans `src/content/`, ils offrent un texte brut, propre et dépourvu de balises d’interface. C’est la voie la plus directe pour récupérer la structure logique d’un article (titres, listes, citations, notes de bas de page). En revanche, les composants MDX interactifs et les transformations typographiques appliquées lors du *build* Astro (comme l’insertion automatique d’espaces fines insécables via Rehype) n’y figurent pas encore.
2. **Le HTML compilé (`dist/`) :** généré après l’exécution d’Astro, ce code contient le texte définitif tel qu’il s’affiche dans le navigateur, avec toutes ses règles typographiques déjà appliquées. En isolant uniquement la balise `<article>`, Pandoc récupère un contenu typographiquement abouti.

## Quel format de sortie choisir pour InDesign ?

Pandoc ne génère pas de fichier `.indd` natif — format propriétaire fermé d’Adobe —, mais il propose deux formats d’échange parfaitement reconnus par InDesign :

### Le format `.icml` (InCopy Markup Language)

C’est la solution la plus fidèle à la logique d’InDesign. Le format `.icml` est un fichier XML conçu par Adobe pour les flux éditoriaux entre rédacteurs et maquettistes.

* **Importation non destructive :** via **Fichier > Importer** (`Cmd + D` ou `Ctrl + D`), le texte s’insère dans vos blocs tout en conservant un lien dynamique dans le panneau **Liens**. Si le texte source est mis à jour et reconverti par Pandoc, InDesign propose d’actualiser le contenu sans détruire la mise en pages.
* **Génération automatique des feuilles de style :** Pandoc crée et nomme automatiquement les styles de paragraphes (`Header1`, `Header2`, `BodyText`, `Blockquote`) et les styles de caractères (`Italic`, `Bold`, `Superscript`). Il suffit ensuite de redéfinir ces styles dans votre gabarit InDesign.
* **Gestion native des notes :** les notes de bas de page Markdown (`[^1]`) sont converties en véritables notes dynamiques InDesign, numérotées et placées automatiquement en pied de colonne.

### Le format `.docx` (Microsoft Word)

Plus familier dans les chaînes éditoriales traditionnelles, le `.docx` constitue une alternative utile lorsqu’une étape de relecture ou de correction collaborative est prévue avant la mise en pages. Il permet en outre de s’appuyer sur un document de référence (`--reference-doc`) pour pré-mapper certains styles avant l’importation dans InDesign.

## Avantages et limites de la conversion Astro → Pandoc → InDesign

| Critère | Avantages | Limites et précautions |
| :--- | :--- | :--- |
| **Structure et hiérarchie** | Conversion fidèle des niveaux de titres, listes, citations et emphases en feuilles de style InDesign. | Les styles générés par Pandoc portent des noms génériques anglais (`BodyText`, `Header1`) qu’il faut remapper vers votre charte. |
| **Notes de bas de page** | Transformation automatique en véritables notes dynamiques InDesign (`Footnote`), sans bricolage manuel. | Les notes très complexes contenant plusieurs paragraphes ou tableaux demandent une vérification visuelle. |
| **Typographie française** | Conservation intégrale des caractères Unicode, dont l’espace fine insécable (`U+202F`) et les guillemets français. | Les ligatures et petites capitales gérées uniquement en CSS (`font-variant-caps: small-caps`) ne sont pas transmises automatiquement ; il faut les réappliquer via le style de caractère InDesign. |
| **Tableaux** | Les tableaux Markdown ou HTML sont convertis en vrais objets tableaux InDesign. | Les largeurs de colonnes, filets et fonds de cellules doivent être reformatés via des styles de tableau dans InDesign. |
| **Images et illustrations** | Pandoc lie les images locales si l’option `--resource-path` pointe vers les dossiers `public/` ou `src/assets/`. | Les images distantes, les composants Astro `<Picture />` optimisés ou les SVG complexes nécessitent souvent un réassemblage manuel. |
| **Composants MDX et code** | Les blocs de code conservent leur chasse fixe grâce au style `CodeBlock`. | Les composants interactifs JSX/MDX sont ignorés ou doivent être nettoyés en amont depuis le HTML compilé. |
| **Automatisation** | L’exportation peut être déclenchée à la demande depuis **GitHub Actions** sans aucun terminal local, y compris depuis un iPad. | La mise en pages finale (gabarits, foliotage, gestion des veuves et orphelines, export PDF/X-4) reste entièrement manuelle dans InDesign. |

## Une passerelle éditoriale, pas un moteur de mise en pages

Le couple **Astro + Pandoc** excelle dans la préparation éditoriale : il élimine les tâches répétitives de balisage, garantit l’intégrité typographique du texte et préserve le lien entre la source numérique et le fichier de mise en pages.

En revanche, Pandoc ne remplace pas le travail du maquettiste. Une fois le fichier `.icml` importé dans InDesign, tout l’art de la mise en pages imprimée reprend ses droits : réglage des grilles de ligne de base, équilibre des blancs, césures, gestion des veuves et des orphelines, et préparation des fichiers haute définition pour l’imprimeur.
