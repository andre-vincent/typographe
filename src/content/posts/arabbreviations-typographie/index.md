---
title: Guide des abréviations et de la datation en typographie soignée
excerpt: >-
  Maîtriser les abréviations, exposants et règles de datation pour la rédaction
  de contenu en français sous le framework Astro.
category: Typographie
date: 2026-11-06
updatedDate: 2026-12-03
author:
  name: André Vincent
  role: “Webmestre de ce site. Typographe, enseignant, syndicaliste"
featured: false
draft: false
---
En typographie soignée en français, les formes réduites des mots suivent des règles strictes. Ce guide récapitule les abréviations courantes, la gestion de la datation et leur implémentation technique dans le générateur de site statique (SSG) Astro.

## 1. Les abréviations civiles et professionnelles

### Titres civils et civilités
L'utilisation des exposants (lettres supérieures) est la norme rigoureuse en presse écrite :
* **M.** : Monsieur (pluriel : **MM.**) — *Attention : « Mr » est un anglicisme à bannir.*
* **M<sup>me</sup>** : Madame (pluriel : **M<sup>mes</sup>**)
* **M<sup>lle</sup>** : Mademoiselle (pluriel : **M<sup>lles</sup>**)
* **Mgr** : Monseigneur

### Titres professionnels et honorifiques
* **M<sup>e</sup>** : Maître (avocats, notaires, huissiers ; pluriel : **M<sup>es</sup>**)
* **Dr** : Docteur (le pluriel est **Drs**) — *Pas d'exposant.*
* **Pr** : Professeur (le pluriel est **Prs**) — *Pas d'exposant.*
* **PDG** : Président-directeur général

### La règle typographique du point final
* **Pas de point final** si l'abréviation se termine par la dernière lettre du mot complet (ex: `M<sup>me</sup>` pour Mada**me**, `Dr` pour Docte**ur**).
* **Point final obligatoire** si l'abréviation est coupée avant la fin (ex: `M.` pour **M**onsieur).

---

## 2. Règles de datation et de chronologie

### Siècles et millénaires
Les siècles s'écrivent obligatoirement en **chiffres romains majuscules** suivis d'un exposant :
* **XXI<sup>e</sup> siècle** (et non `21ème` ou `XXIème`).
* **I<sup>er</sup> siècle** (et non `Ier`).

### L'écriture des dates
* **Le 1<sup>er</sup> novembre** : Le premier jour du mois prend toujours l'exposant **<sup>er</sup>**.
* **Le 2 novembre** : Tous les autres jours s'écrivent simplement en chiffres arabes (sans `e` ni `ème`).
* **Les décennies** : On écrit **les années 1990** ou **les années 90** (sans « s » final).

### Les heures et durées
* **14&nbsp;h&nbsp;30** : L'abréviation de l'heure est un **h** minuscule, impérativement entouré d'espaces.
* **14&nbsp;h** : Si l'heure est pile, on n'ajoute pas de zéros.

---

## 3. Implémentation technique pour Astro (Markdown / MDX)

### Gestion des exposants
Pour garantir une compatibilité totale sans dépendances dans vos fichiers `.md` ou `.mdx`, utilisez les balises HTML `<sup>` :
```markdown
Le XXI<sup>e</sup> siècle a commencé le 1<sup>er</sup> janvier 2001.
```

### Éviter les retours à la ligne brisés
En typographie, il est incorrect de séparer un nombre de son unité (ex: avoir `14` en fin de ligne et `h` au début de la suivante). Utilisez l'entité d'espace insécable `&nbsp;` :

```markdown
La réunion commence à 14&nbsp;h&nbsp;30 précises.
```

### Tableau de correspondance Express pour Astro

| Résultat visuel | Code Markdown à insérer |
| :--- | :--- |
| **XXI<sup>e</sup>** | `XXI<sup>e</sup>` |
| **1<sup>er</sup>** | `1<sup>er</sup>` |
| **M<sup>me</sup>** | `M<sup>me</sup>` |
| **M<sup>e</sup>** | `M<sup>e</sup>` |
| **14&nbsp;h&nbsp;30** | `14&nbsp;h&nbsp;30` |
| **n<sup>o</sup>** | `n<sup>o</sup>` |


## Traitement des abréviations et des chiffres romains par les lecteurs d’écran

> Analyse du comportement des moteurs de synthèse vocale (NVDA, VoiceOver, JAWS) face aux abréviations courantes et aux chiffres romains, accompagnée des bonnes pratiques d’accessibilité web.



### Les titres de civilité (règle générale : bien compris)

Les synthèses vocales reconnaissent presque toutes les formes standard, à condition de respecter la typographie française (pas de point lorsque la dernière lettre du mot est présente) :

* **`M.`** : lu *« Monsieur »* (grâce au point). Sans point (`M`), il est lu *« M »* (la lettre).
* **`M<sup>me</sup>` / `M<sup>mes</sup>`** : lus *« Madame »* / *« Mesdames »*. (Écrire `Mme.` avec un point peut parfois perturber la pause de fin de phrase.)
* **`D<sup>r</sup>` / `D<sup>re</sup>`** : lus *« Docteur »* / *« Docteure »* devant un nom propre, bien que `Dre` soit parfois lu *« D-R-E »* par les moteurs plus anciens ou configurés en français européen.
* **`M<sup>e</sup>`** (Maître) : **très risqué.** Devant un nom propre (`M<sup>e</sup> Tremblay`), les synthèses vocales le confondent presque systématiquement avec le pronom personnel *« me »* (comme dans *« il me parle »*).

### Les abréviations courantes dans le texte

* **`etc.`** : toujours lu *« et cetera »*.
* **`p. ex.`** : généralement lu *« par exemple »*, mais parfois *« P. ex »* selon le moteur.
* **`c.-à-d.`** : souvent mal lu (*« C point tiret à tiret D »*). Il est préférable de l’écrire au long sur le web.
* **`n<sup>o</sup>` / `n<sup>os</sup>`** (numéro) : écrit correctement (`n<sup>o</sup> 5` avec le « o » en exposant), il est souvent lu *« numéro 5 »*. Écrit `n°` avec le symbole degré (`U+00B0`), certains moteurs lisent *« n degrés »*. Écrit `No` avec une majuscule, il risque d’être lu *« non »* (en anglais) ou *« no »*.

### Les unités de mesure et de temps

* **Système international (`km`, `kg`, `cm`, `ml`)** : parfaitement lus (*« kilomètres »*, *« kilogrammes »*), à condition d’être précédés d’un chiffre et d’une espace insécable (ex. : `10 kg`). Isolés dans un texte, ils sont épelés.
* **Le temps (`h`, `min`, `s`)** : `14 h 30` est lu *« quatorze heures trente »*. En revanche, `5 min` est très souvent lu *« cinq min »* (phonétiquement) ou *« cinq minimum »* plutôt que *« cinq minutes »*.

### Les sigles et acronymes

* **Acronymes prononçables (`Unesco`, `Otan`, `Cégep`, `RAMQ`)** : s’ils comportent des voyelles alternées, le moteur tente de les lire comme un mot (*« Unes-co »*, *« O-tan »*). *(Note : selon l’Imprimerie nationale, les acronymes prononçables de plus de quatre lettres prennent une capitale initiale et se composent en bas de casse.)*
* **Sigles (`SNCF`, `STM`, `OQLF`, `PDF`)** : composés de consonnes, ils sont épelés lettre par lettre (*« S-T-M »*). Attention : si vous ajoutez des points (`S.T.M.`), le lecteur d’écran marquera une micro-pause entre chaque lettre, ce qui ralentit l’écoute.

### Bonnes pratiques pour l’accessibilité web (WCAG)

* **Évitez la balise `<abbr title="...">` pour corriger la prononciation** : contrairement à une idée reçue, la majorité des lecteurs d’écran **ignorent l’attribut `title`** par défaut lors de la lecture continue. L’attribut `title` n’est utile que pour les utilisateurs voyants qui survolent le mot à la souris.
* **Privilégiez la forme longue** : sur le web, l’espace n’est pas limité comme sur le papier. Écrire *« par exemple »*, *« c’est-à-dire »* ou *« Maître »* au long élimine tout risque d’erreur vocale et facilite la lecture pour tous (y compris les personnes ayant des troubles cognitifs).
* **Développez à la première occurrence** : pour les sigles, écrivez le nom complet la première fois, suivi du sigle entre parenthèses : *« la Société de transport de Montréal (STM) »*.

---

### Le traitement des chiffres romains

**Les moteurs de synthèse vocale (NVDA, VoiceOver, JAWS) épellent la grande majorité des chiffres romains lettre par lettre (ex. : `XIV` est lu *« X-I-V »*), sauf dans quelques contextes très précis comme les noms de souverains ou les siècles bien formatés.** Les synthèses vocales ont beaucoup de mal à distinguer un chiffre romain d’un sigle ou d’un mot ordinaire.

#### Le comportement des moteurs vocaux par cas d’usage

* **Les noms de souverains et de papes (`Louis XIV`, `Élisabeth II`)** : c’est le cas le mieux géré. Lorsqu’un chiffre romain suit un prénom royal ou papal connu, les moteurs récents le traduisent correctement en nombre cardinal (*« Louis quatorze »*, *« Élisabeth deux »*). Attention : `I` seul (ex. : `François I<sup>er</sup>`) fonctionne s’il est suivi de `er` en exposant (*« François premier »*), sinon il risque d’être lu *« François i »*.
* **Les siècles et millénaires (`<span style="font-variant: small-caps;">xxi</span><sup>e</sup> siècle`, `<span style="font-variant: small-caps;">iii</span><sup>e</sup> millénaire`)** : la présence de la terminaison ordinale (`e` ou `er`, en exposant `<sup>e</sup>`) aide souvent le moteur à comprendre qu’il s’agit d’un nombre. Ainsi, `XXI<sup>e</sup> siècle` est fréquemment lu *« vingt et unième siècle »*. Sans le `e` (ex. : `siècle XXI`), il sera épelé *« siècle X-X-I »*.
* **Les chapitres, actes et tomes (`Chapitre IV`, `Acte II`, `Tome V`)** : presque systématiquement épelés (*« Chapitre I-V »*, *« Tome V »*). Le mot *« Tome »* suivi de *« V »* donne un résultat particulièrement déroutant à l’oreille.
* **Les événements et compétitions (`Super Bowl LVIII`, `Jeux de la XXXIII<sup>e</sup> Olympiade`)** : systématiquement épelés (*« L-V-I-I-I »*), rendant l’information très difficile à comprendre mentalement pour l’utilisateur.
* **Les petites capitales (`<span style="font-variant: small-caps;">xix</span><sup>e</sup> siècle`)** : si le chiffre romain est écrit en minuscules puis mis en petites capitales via CSS (`font-variant: small-caps`), certains moteurs le lisent comme un mot phonétique bizarre (ex. : `xix` lu *« ksiks »* ou `iv` lu *« if »*).

#### Bonnes pratiques pour l’accessibilité web

* **Privilégiez les chiffres arabes dès que possible** : sur le web, les recommandations en accessibilité (et en lisibilité générale) conseillent de remplacer les chiffres romains par des chiffres arabes partout où la typographie ne l’interdit pas formellement : écrivez *« Chapitre 4 »*, *« Tome 5 »*, *« Acte 2 »* ou *« 21<sup>e</sup> siècle »* (bien que les règles typographiques exigent les petites capitales pour les siècles en édition soignée, les chiffres arabes restent fortement recommandés pour l’accessibilité numérique).
* **Utilisez les lettres latines standard (ASCII)** : n’utilisez jamais les caractères Unicode dédiés aux chiffres romains (bloc `U+2160` à `U+2188`, comme `Ⅻ` en un seul caractère). Ils sont très mal reconnus par les lecteurs d’écran, qui les ignorent souvent complètement ou annoncent *« caractère inconnu »*. Écrivez toujours `XII` avec les lettres majuscules standard `X`, `I`, `I`.
* **Corrigez la lecture si le chiffre romain est obligatoire** : si vous devez conserver la graphie en chiffres romains (par exemple dans un texte littéraire ou historique), vous pouvez masquer le chiffre romain à la synthèse vocale et lui fournir l’équivalent en toutes lettres :

```html
<span aria-hidden="true">Louis XIV</span>
<span class="sr-only">Louis quatorze</span>
```

*(Note : la classe `.sr-only` cache visuellement le texte tout en le laissant lisible par les lecteurs d’écran.)*

