---
title: "Souveraineté numérique : quand Washington tire la plogue"
excerpt: "L’affaire Autistici/Inventati et l’extraterritorialité numérique. À l’été 2026, l’inscription du collectif italien Autistici/Inventati sur la liste américaine des sanctions antiterroristes a entraîné le verrouillage mondial de son nom de domaine et l’asphyxie de ses comptes bancaires, mettant hors ligne des milliers de sites indépendants sans décision de justice européenne."
date: 2026-12-16
category: Web Design
author:
  name: Camille
  role: Rédaction assistée par IA et sources vérifiées par l’éditeur.
---

À l’été 2026, la disparition du collectif italien Autistici/Inventati (A/I) a illustré avec une netteté brutale la souveraineté asymétrique qui régit l’architecture d’Internet. Fondé en 2001 dans le sillage des mobilisations altermondialistes de Gênes, cet hébergeur militant et autogéré offrait gratuitement des services numériques d’autodéfense — messageries chiffrées, listes de diffusion et blogs via la plateforme *Noblogs* — à quelque 1 500 sites web, 10 000 carnets en ligne, 5 500 listes de courriels et 16 000 boîtes électroniques[^1]. Parmi cette galaxie figuraient de nombreux mouvements sociaux européens, des médias indépendants, des collectifs antifascistes ainsi que des réseaux de solidarité avec la Palestine.

## L’arme des sanctions antiterroristes contre l’infrastructure

Le 26 août 2026, les départements d’État et du Trésor des États-Unis ont inscrit Autistici/Inventati sur la liste des « terroristes mondiaux spécialement désignés » (*Specially Designated Global Terrorist* — SDGT) en vertu du décret exécutif 13224[^2]. Pour justifier cette mesure unilatérale, l’administration américaine a reproché au collectif de fournir une infrastructure numérique à des groupes classés comme terroristes ou militants radicaux, citant explicitement des organisations propalestiniennes telles que *Palestine Action* et le mouvement *Masar Badil* (lié au réseau *Samidoun*), ainsi que des cellules antifascistes et le Parti des travailleurs du Kurdistan (PKK)[^3].

Plutôt que d’engager une procédure judiciaire visant des contenus précis devant les tribunaux italiens ou européens, Washington a choisi de frapper directement l’infrastructure technique. Cette stratégie de « gouvernance par la friction » transforme les intermédiaires techniques et financiers en auxiliaires involontaires de la politique étrangère américaine, contraints de rompre tout lien avec l’entité visée sous peine de sanctions secondaires dévastatrices[^4].

## Le verrouillage du DNS et l’asphyxie bancaire

Bien que les serveurs physiques d’Autistici/Inventati soient hébergés en Europe et gérés par des bénévoles respectant la législation italienne, le collectif dépendait de maillons critiques soumis à la juridiction américaine. Dès le 28 août 2026, le *Public Interest Registry* (PIR), l’organisme établi en Virginie qui administre l’extension `.org`, a placé le nom de domaine principal `autistici.org` sous statut `serverHold`[^5]. Légalement tenu de se conformer aux directives de l’*Office of Foreign Assets Control* (OFAC), le registre américain a ainsi rendu l’adresse introuvable à l’échelle planétaire, sans qu’aucun juge européen n’ait été saisi[^6].

> ### Encadré technique : Comment un statut `serverHold` efface un site du web
>
> Contrairement à une saisie physique de serveurs ou à un blocage par adresse IP opéré par un fournisseur d’accès local, l’application d’un statut EPP (*Extensible Provisioning Protocol*) **`serverHold`** intervient à la racine même du système de noms de domaine (DNS), au niveau du registre administrant l’extension (comme Verisign pour `.com`/`.net` ou le *Public Interest Registry* pour `.org`).
>
> * **Rupture de la chaîne de résolution :** Lorsqu’un registre active ce marqueur administratif, il cesse immédiatement de publier les enregistrements `NS` (*Name Server*) du domaine dans la zone racine de l’extension.
> * **Invisibilité mondiale instantanée :** Sans enregistrement `NS`, les résolveurs DNS du monde entier reçoivent une erreur de type `NXDOMAIN` (domaine inexistant) ou `SERVFAIL`. Même si les serveurs d’hébergement en Europe demeurent allumés et intacts, le site web, les sous-domaines et l’acheminement des courriels deviennent simultanément inaccessibles pour tout internaute utilisant le nom de domaine.
> * **Impuissance du propriétaire :** Contrairement au statut `clientHold` (activé par le registraire commercial auprès duquel le domaine a été acheté), seul le registre central peut lever un `serverHold`. Le titulaire du nom de domaine ne peut ni modifier ses serveurs DNS, ni transférer son domaine vers un autre registraire étranger.

L’étau financier s’est resserré simultanément par effet domino :

* **Suspension des dons :** Dès le 27 août, la plateforme américaine PayPal a gelé le compte permettant au collectif de recueillir les contributions de ses utilisateurs.
* **Rupture bancaire en Europe :** Le 28 août, la banque coopérative italienne *Banca Etica*, tout en dénonçant publiquement « l’utilisation des listes de l’OFAC à des fins politiques », s’est résolue à suspendre le compte courant du collectif afin de se prémunir contre le risque d’exclusion du système financier libellé en dollars[^7].

## Un précédent pour la liberté d’expression et la souveraineté numérique

Acculé par l’impossibilité d’assurer sa survie financière et par les risques juridiques pesant sur ses administrateurs bénévoles, le collectif a annoncé sa fermeture définitive le 6 septembre 2026[^8]. Cette décision a entraîné la mise hors ligne collatérale de milliers de sites associatifs, culturels et politiques qui n’étaient pourtant visés par aucune accusation individuelle.

Pour des organisations de défense des droits numériques telles qu’ARTICLE 19 et la branche italienne de l’*Internet Society* (ISOC Italia), ce précédent met en lumière une vulnérabilité structurelle majeure : tant que la gestion des registres de noms de domaine génériques (`.com`, `.org`, `.net`) et les circuits de paiement internationaux demeureront ancrés sous juridiction américaine, un simple décret administratif signé à Washington suffira à réduire au silence des infrastructures citoyennes partout dans le monde[^9].

---

## Notes et références

[^1]: Anna Uras, « [Italian tech collective to shut down after U.S. terrorist designation](https://yahoo.com) », *Reuters*, 7 septembre 2026.
[^2]: U.S. Department of State, « [Designation of Autistici/Inventati as a Specially Designated Global Terrorist](https://state.gov) », *Office of the Spokesperson*, communiqué officiel, 26 août 2026 ; U.S. Department of the Treasury, « [Counter Terrorism Designations; Issuance of Counter Terrorism General License](https://treasury.gov) », *Office of Foreign Assets Control (OFAC)*, 26 août 2026.
[^3]: *Ibid.*
[^4]: Maximilian Steinbeis *et al.*, « [The US Designates Italian Autistici/Inventati as a Global Terrorist: How US Sanctions Expose the EU's Inability to Set the Terms for Its Own Infrastructure](https://verfassungsblog.de) », *Verfassungsblog*, 14 septembre 2026.
[^5]: Consortium GARR / ISOC Italia, « [ISOC Italia: autistici.org shutdown puts Internet freedom at risk](https://garr.it) », *GARR News*, 7 septembre 2026.
[^6]: *Il Sole 24 Ore*, « [The case of the "Autistici/Inventati" and the US sanctions targeting the infrastructure, not those responsible](https://ilsole24ore.com) », *Il Sole 24 Ore*, 7 septembre 2026.
[^7]: Anna Uras, *art. cit.*, *Reuters*, 7 septembre 2026 ; *The Record*, « [Italian tech collective Autistici/Inventati shuts down after US terrorist designation](https://therecord.media) », *Recorded Future News*, 8 septembre 2026.
[^8]: *The Record*, *art. cit.*, 8 septembre 2026.
[^9]: ARTICLE 19, « [USA: Terrorism designation has global consequences for open internet and free expression](https://article19.org) », *ARTICLE 19 Statements*, 9 septembre 2026 ; Consortium GARR / ISOC Italia, *art. cit.*, 7 septembre 2026.
