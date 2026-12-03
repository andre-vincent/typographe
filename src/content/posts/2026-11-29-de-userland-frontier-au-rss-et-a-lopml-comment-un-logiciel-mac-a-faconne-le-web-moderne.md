---
title: De UserLand Frontier au RSS et à l'OPML
excerpt: >-
  Comment un logiciel Mac a façonné le Web moderne. Retour sur l'architecture
  pionnière de UserLand Frontier sur Mac dans les années 1990 et son rôle
  décisif dans l'invention des blogs, du format RSS, du podcasting et de l'OPML.
category: Design Web
date: 2026-11-29
updatedDate: 2026-11-29
author:
  name: Camille
  role: >-
    Pseudo pour écriture généré par IA assisté par l’éditeur de ce site pour fin
    de démonstration des capacités de ce modèle template)
featured: false
draft: true
---
Dans les années 1990 et au début des années 2000, bien avant l'avènement des gestionnaires de contenu modernes et des générateurs de sites statiques, **UserLand Frontier** s'est imposé sur Macintosh comme un laboratoire d'innovation exceptionnel. 

Sous l'impulsion de son créateur Dave Winer, cet environnement tout-en-un combinait une base de données orientée objet, un moteur de scripts (UserTalk) et un serveur web intégré. C'est sur cette architecture singulière que sont nés les fondements de la syndication web moderne : les premiers blogs, le format **RSS**, le **podcasting** et le standard **OPML**.

## 1. L'architecture de UserLand Frontier sur Mac

Pour comprendre comment Frontier permettait de créer et de diffuser des sites directement sur Internet, il faut d'abord observer son approche radicalement différente de la gestion des fichiers.

### Stockage dans une base de données objet (`.root`)

Contrairement aux sites classiques composés de centaines de fichiers HTML éparpillés dans des dossiers sur un disque dur, Frontier stockait l'intégralité d'un projet dans un fichier unique appelé *Object Database* (reconnaissable à son extension `.root`).

- **Une structure hiérarchique :** Les pages, les textes, les images, les gabarits (*templates*) et les scripts étaient organisés sous forme de tables imbriquées les unes dans les autres.
- **Un éditeur intégré :** Le logiciel incluait un éditeur de texte et de plans (*outliner*) permettant de rédiger et de structurer le contenu directement au sein de cette base de données.

### Séparation du fond et de la forme

Frontier a été l'un des précurseurs des systèmes de gestion de contenu (CMS) modernes en dissociant la rédaction du rendu visuel :

- **Gabarits et macros :** Les auteurs rédigeaient du texte brut ou semi-structuré, tandis que les designers concevaient des modèles HTML contenant des macros écrites en langage **UserTalk**.
- **Rendu automatique :** Lors de la génération d'une page, Frontier assemblait dynamiquement le texte, le gabarit, les menus de navigation et les métadonnées (comme l'ajout automatique de balises `<p>` ou de liens actifs).

### Trois modes de diffusion sur Internet

Selon l'époque et la version utilisée (notamment à partir de Frontier 4 et 5), le logiciel proposait trois méthodes distinctes pour publier un site en ligne :

1. **La publication statique via FTP :** Frontier compilait l'ensemble de la base de données en fichiers HTML statiques sur le disque dur du Mac, puis utilisait son client FTP intégré (ou pilotait un logiciel tiers comme Fetch via Apple Events) pour transférer automatiquement les pages modifiées vers un serveur web externe. Un fonctionnement étonnamment proche des générateurs de sites statiques actuels comme Astro !
2. **Le moteur CGI derrière un serveur Mac :** Dans les premières versions web, Frontier tournait en arrière-plan sur le Mac aux côtés d'un serveur HTTP dédié (tel que WebSTAR). Lorsqu'un internaute demandait une page, WebSTAR transmettait la requête à Frontier via des scripts CGI, et Frontier générait la page à la volée.
3. **Le serveur HTTP natif (à partir de Frontier 5/6) :** UserLand a ensuite intégré un serveur web multithread directement dans l'application. Le Mac devenait alors lui-même le serveur Internet : Frontier écoutait les requêtes entrantes (sur le port 80 ou un port redirigé sous Mac OSX), puisait dans son dossier *Guest Databases* (`www`), exécutait les scripts nécessaires (comme le moteur de blog **Manila**) et renvoyait directement la page HTML au navigateur du visiteur.

### Automatisation et syndication en arrière-plan

Frontier utilisait des tâches planifiées (*agents* en arrière-plan) pour mettre à jour les sites en continu. C'est précisément cette capacité d'automatisation qui a permis à Dave Winer de concevoir et de populariser les protocoles d'API web (XML-RPC) ainsi que les premiers flux de syndication.

## 2. Le rôle de Frontier dans le développement du format RSS

Entre 1997 et 2002, UserLand Frontier a servi de laboratoire technique et de moteur de diffusion pour la naissance et l'évolution du format **RSS**. Si Netscape a créé l'appellation officielle en 1999, c'est l'architecture de Frontier qui a permis de concevoir l'ancêtre direct du RSS, d'en automatiser la génération et d'en faire le standard de la syndication web.

### L'ancêtre direct : le format `scriptingNews` (1997)

- **Un besoin né sur Frontier :** En décembre 1997, Dave Winer publiait son blog *Scripting News* à l'aide de Frontier. Pour partager ses actualités en temps réel avec d'autres sites, il a programmé dans Frontier un script qui exportait automatiquement ses billets dans un fichier XML nommé `scriptingNews.xml`.
- **L'influence sur Netscape :** Lorsque Netscape a lancé son portail *My Netscape Network* en mars 1999 avec le format **RSS 0.90**, celui-ci s'inspirait directement des travaux de Winer et assurait la compatibilité avec le format `scriptingNews`.

### La convergence et la reprise en main par UserLand (1999–2000)

- **Les limites du premier RSS :** Le RSS 0.90 de Netscape reposait sur une syntaxe complexe (RDF) et ne permettait de diffuser que de simples listes de liens. Frontier générait déjà des flux plus riches capables de contenir des paragraphes entiers.
- **RSS 0.91 et l'abandon de Netscape :** En juillet 1999, Netscape a simplifié le format avec **RSS 0.91** en intégrant plusieurs balises issues du format `scriptingNews` de Frontier. Peu après son rachat par AOL, Netscape a abandonné le projet. En juin 2000, UserLand Software a officiellement publié sa propre spécification de **RSS 0.91** et en a assuré la pérennité.

### Le moteur de l'écosystème : agrégation, blogs et podcasts (2000–2002)

Frontier n'était pas seulement un outil pour *créer* des flux, il est devenu l'infrastructure complète pour les *consommer* et les *étendre* :

- **L'automatisation native :** Grâce à son moteur de scripts UserTalk et sa base de données objet, Frontier et ses dérivés (le CMS **Manila** et l'application **Radio UserLand**) généraient nativement et sans effort un flux RSS pour chaque blog créé.
- **Les premiers agrégateurs :** UserLand a utilisé Frontier pour propulser **://userland.com** (1999), l'un des premiers agrégateurs de flux RSS en ligne, suivi de **Radio UserLand** (2001), qui combinait sur le poste de l'utilisateur un éditeur de blog et un lecteur de flux RSS.
- **L'invention de la balise `<enclosure>` et du podcasting :** En décembre 2000, dans **RSS 0.92**, Dave Winer a ajouté l'élément `<enclosure>` permettant d'attacher un fichier audio (MP3) à un billet de blog. Cette fonctionnalité, testée et déployée via Frontier et Radio UserLand en collaboration avec Adam Curry, a techniquement donné naissance au **podcasting**.
- **RSS 2.0 :** En août 2002, UserLand a finalisé **RSS 2.0** (*Really Simple Syndication*), devenu le standard mondial adopté par les grands médias comme le *New York Times*.

### Chronologie de l'évolution du RSS autour de Frontier


| Date | Étape | Rôle de Frontier / UserLand |
| -------------- | ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| **Déc. 1997** | Format `scriptingNews` | Premier flux de syndication XML généré automatiquement par Frontier pour le blog *Scripting News*. |
| **Mars 1999** | RSS 0.90 (Netscape) | Netscape lance RSS pour son portail en s'appuyant sur le modèle `scriptingNews`. |
| **Juil. 1999** | RSS 0.91 (Netscape) | Netscape simplifie le format en adoptant les balises de syndication de UserLand. |
| **Juin 2000** | RSS 0.91 (UserLand) | Après le retrait de Netscape, UserLand reprend le flambeau et publie la spécification sur son serveur Frontier. |
| **Déc. 2000** | RSS 0.92 | Ajout de la balise `<enclosure>` dans l'écosystème UserLand, posant les bases techniques du podcast. |
| **Août 2002** | RSS 2.0 | Publication de la version finale par UserLand, ensuite cédée à l'Université Harvard en 2003 pour en garantir la gratuité et l'ouverture. |


## 3. La naissance du format OPML et son héritage actuel

Parallèlement au développement du RSS, UserLand a donné naissance à un autre standard indispensable du web ouvert : le format **OPML** (*Outline Processor Markup Language*), créé en 2000 par Dave Winer comme format de fichier natif pour l'éditeur de plans de Radio UserLand.

### La naissance d'OPML dans l'écosystème UserLand

- **L'héritage des logiciels de plans (*outliners*) :** Avant de fonder UserLand, Dave Winer s'était spécialisé dans les logiciels de structuration d'idées (*Living Videotext* dans les années 1980). L'interface entière de Frontier reposait déjà sur des listes hiérarchiques dépliables.
- **Le besoin d'un format ouvert XML (septembre 2000) :** Lors du développement de **Radio UserLand** (le descendant de Frontier orienté blogs et agrégation), Winer cherchait un moyen simple et ouvert d'enregistrer et d'échanger ces arborescences sur le Web. Il a donc conçu une grammaire XML minimaliste articulée autour d'une balise centrale récursive : `<outline>`.
- **La bascule vers le RSS (2002) :** Pour permettre aux utilisateurs de Radio UserLand de sauvegarder ou de partager leur liste de flux RSS (organisée par dossiers thématiques), UserLand a utilisé OPML comme format d'exportation. Les lecteurs RSS concurrents (comme NetNewsWire sur Mac ou Bloglines) ont rapidement adopté cette compatibilité pour faciliter l'importation des abonnements, propulsant OPML au rang de standard de fait (finalisé en version **OPML 2.0** en 2007).

### Les utilisations actuelles du format OPML

Plus de 25 ans après sa création, le format OPML reste omniprésent dès qu'il s'agit de manipuler des données hiérarchiques ou de garantir la portabilité des sources d'information :

- **Migration et sauvegarde de lecteurs RSS :** C'est son usage principal. Tous les agrégateurs modernes (NetNewsWire, Feedly, Inoreader, FreshRSS, Reeder) permettent d'exporter ou d'importer un fichier `.opml`. Ce fichier agit comme un véritable « passeport » contenant les adresses URL de vos flux (`xmlUrl`) et leur classement par dossiers, évitant tout enfermement propriétaire (*vendor lock-in*).
- **Portabilité des abonnements de podcasts :** Comme les balados reposent sur le protocole RSS, la majorité des applications d'écoute (Pocket Casts, Overcast, AntennaPod) utilisent OPML pour transférer vos émissions suivies d'une application ou d'un appareil à un autre.
- **Partage de veille et de sélections (*blogrolls*) :** Des journalistes, chercheurs, communautés GitHub ou médias publient des fichiers OPML thématiques (par exemple « les meilleurs flux tech » ou « les balados de fiction audio ») qu'il suffit d'importer en un clic pour s'abonner à tout un bouquet de sources.
- **Logiciels d'écriture et de cartes mentales :** Fidèle à sa vocation première, OPML sert toujours de format d'échange entre les outils de prise de notes structurée, de scénarisation et de *mind-mapping* (comme Scrivener, OmniOutliner, Workflowy, Dynalist ou FreeMind).

## Conclusion

De sa base de données objet sur Macintosh jusqu'à l'invention des balises `<enclosure>` et `<outline>`, **UserLand Frontier** a posé les briques fondamentales de la publication décentralisée. À l'heure où les générateurs de sites statiques modernes (comme Astro) et le web indépendant connaissent un regain d'intérêt, l'héritage technique de Frontier — séparation stricte du contenu et de la présentation, génération statique, syndication ouverte via RSS et portabilité des abonnements via OPML — demeure plus pertinent que jamais.

## 4. L'enjeu de l'internationalisation : langues, encodage et bataille des dates

Si Frontier a posé les bases techniques de la syndication web, le déploiement mondial du RSS a rapidement révélé un biais culturel et technique : sa forte dépendance à la langue anglaise.

### Les premiers pas vers le multilinguisme dans RSS 0.91

Alors que la toute première version (**RSS 0.90**, mars 1999) imposait l'encodage US-ASCII et ne permettait pas de déclarer la langue d'un site, **RSS 0.91** (juillet 1999) a introduit deux avancées essentielles pour la diffusion internationale :

* **La balise `<language>` :** Elle permet désormais d'indiquer explicitement la langue du flux à l'aide des codes normalisés (ex. : `fr`, `fr-ca`, `en-us`, `es`).
* **L'abandon de l'ASCII strict :** L'autorisation d'utiliser des encodages XML standards comme **UTF-8** ou `ISO-8859-1` dans l'en-tête du document a enfin permis d'afficher correctement les accents et les alphabets non latins.

### Le verrou anglophone des dates : RFC 822 contre ISO 8601

Malgré ces progrès, un obstacle majeur subsistait : le format des dates. Dans **RSS 0.91** puis **RSS 2.0** (2002), Dave Winer a imposé l'usage de la norme **RFC 822** (héritée des courriels de 1982) pour la balise `<pubDate>`, par exemple : `Sun, 29 Nov 2026 14:00:00 -0500`.

Ce format exigeait que le jour et le mois soient abrégés **strictement en anglais**. Pourquoi Dave Winer s'est-il entêté à maintenir cette contrainte dans RSS 2.0 ?

1. **Le dogme de la rétrocompatibilité :** Modifier `<pubDate>` vers un format numérique aurait fait planter tous les agrégateurs existants conçus pour RSS 0.91.
2. **Une vision anglo-centrée du protocole :** Aux yeux de Winer, les balises XML relevaient de la plomberie informatique destinée aux machines, déjà équipées pour lire les en-têtes HTTP et courriels en anglais.
3. **La « guerre des formats » :** Adopter la date internationale ISO 8601 aurait donné raison à ses rivaux du W3C qui venaient de lancer **RSS 1.0** (basé sur RDF) avec la balise `<dc:date>`.

Plutôt que de modifier le cœur de RSS 2.0 — qu'il a volontairement gelé en 2002 — Winer a renvoyé les développeurs internationaux vers les espaces de noms XML (*namespaces*), ouvrant la voie à deux stratégies radicalement opposées chez les éditeurs de CMS, avant que le standard concurrent **Atom** (2005) n'impose définitivement la norme numérique **RFC 3339 / ISO 8601** (`2026-11-29T19:00:00Z`).

### Deux philosophies face aux dates : WordPress contre SPIP

Pour gérer le multilinguisme tout en générant du RSS 2.0, les deux grands CMS de l'époque ont choisi des voies opposées :

* **Le pragmatisme de WordPress (`/feed`) :** Fidèle à la lettre de la spécification RSS 2.0, WordPress conserve uniquement `<pubDate>`. Pour éviter qu'une installation française ou japonaise ne génère une date invalide (comme `Dim, 29 Nov...`), son code interne désactive volontairement la traduction (`\$translate = false`) lors de la génération du flux afin de forcer l'anglais technique quel que soit le pays.
* **Le choix de la neutralité avec SPIP (`backend.html`) :** Le CMS libre français a fait le choix inverse en refusant d'imposer l'anglais dans ses fichiers XML. SPIP a écarté `<pubDate>` de son squelette par défaut au profit de la balise Dublin Core **`<dc:date>`** formatée selon la norme universelle **ISO 8601**, complétée par la déclaration `xml:lang` et l'encodage UTF-8 natif.

| Critère | UserLand Frontier (1999–2002) | WordPress (`/feed`) | SPIP (`backend.html`) |
| :--- | :--- | :--- | :--- |
| **Format par défaut** | RSS 0.91 puis RSS 2.0 | RSS 2.0 (Atom sur `/feed/atom`) | RSS 2.0 |
| **Balise de date** | `<pubDate>` | `<pubDate>` uniquement | `<dc:date>` (pas de `<pubDate>`) |
| **Format de date** | RFC 822 (anglais) | RFC 822 (anglais forcé) | ISO 8601 (`AAAA-MM-JJTHH:MM:SSZ`) |
| **Approche multilingue** | Ajout de `<language>` et UTF-8 | Respect strict de RSS 2.0 en forçant l'anglais | Contournement via Dublin Core pour rester neutre |

## Ma contribution au développement du format RSS

Au-delà de mon intérêt pour l'architecture pionnière de UserLand Frontier sur Macintosh, j'ai eu l'occasion de participer directement à cette histoire au milieu des années 2000 au sein de la communauté francophone du logiciel libre **SPIP**, en contribuant à la modernisation de son moteur de syndication et à l'adoption de standards internationaux.

### L'impulsion pour passer de RSS 0.91 à RSS 2.0 (2005)

En 2005, alors que SPIP utilisait encore par défaut un flux **RSS 0.91** vieillissant (`backend.php3`), j'ai publié sur **SPIP-Contrib** des squelettes alternatifs accompagnés d'un guide technique détaillé (*« Syndication - RSS 2.0 et OPML »*) afin de proposer le basculement vers **RSS 2.0** et l'exportation **OPML**.

Cette proposition a alimenté les échanges au sein de la communauté et a servi de base aux discussions qui ont abouti à l'intégration native de RSS 2.0 dans **SPIP 1.9** (via les squelettes officiels `backend.html` et `backend-breves.html`). Plusieurs acteurs du web francophone, tels que le collectif des Médecins Maîtres-Toile dans leur plaidoyer *« Abandonnons RSS 0.91 ! »* en septembre 2005, se sont d'ailleurs appuyés sur mes squelettes et mes recommandations pour encourager cette transition.

### La défense du format international `<dc:date>` face à `<pubDate>`

Dans ma documentation technique (*« Syndication - RSS 2.0 et OPML »*), je me suis attaché à formaliser les raisons pour lesquelles le format **Dublin Core (`<dc:date>`)**, alimenté par le filtre interne `[(#DATE|date_iso)]`, devait prévaloir dans SPIP sur la balise `<pubDate>` (ou `<date>`) :

* **Le respect des règles de non-redondance XML :** Je rappelais la règle stricte des spécifications et validateurs de syndication stipulant qu'un élément ne doit jamais contenir simultanément deux balises de date concurrentes (*« An item must not include both date and dc:date »*).
* **L'adéquation native avec le moteur multilingue de SPIP :** Le format numérique **ISO 8601** porté par `<dc:date>` correspondait exactement à ce que le moteur interne de SPIP filtrait déjà de manière fiable, permettant d'éviter les écueils de localisation liés aux dates anglophones RFC 822 (`<pubDate>`) sur des sites francophones et multilingues.
* **L'accompagnement vers la standardisation (2007) :** Lorsque l'équipe de développement de SPIP a officiellement intégré cette architecture (RSS 2.0 combiné à `<dc:date>`) dans le cœur du CMS avec la branche 1.9.2, j'ai mis à jour mes contributions en août 2007 pour accompagner cette évolution devenue native, tout en continuant de maintenir mes squelettes complémentaires, notamment un squelette OPML dédié à l'exportation de listes de flux RSS.


