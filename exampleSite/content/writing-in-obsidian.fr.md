---
title: "Écrire dans Obsidian"
date: 2026-11-09
author: "A. Martin"
description: "Callouts, surlignage, listes de tâches, taille des images et liens entre notes, tels qu'Obsidian les écrit."
categories: ["Meta"]
series: ["Using RFCish"]
tags: ["obsidian", "markdown", "theme"]
toc: true
---

## Introduction

RFCish lit le Markdown qu'écrit Obsidian, tant qu'il a un équivalent en
Markdown standard. Ouvrez le dossier du site Hugo comme coffre Obsidian :
les articles s'y écrivent, s'y lient et s'y illustrent, puis se publient
tels quels.

## Callouts

Les callouts deviennent des encadrés, étiquetés comme les paragraphes
« Note: » d'une RFC.

> [!note]
> Une note simple. L'étiquette vient du type, traduite avec l'article.

> [!tip] Une idée par callout
> Un titre après le type remplace l'étiquette.

> [!warning]
> Les avertissements et les dangers ont un cadre plein au lieu de tirets.

> [!example]- Replié : cliquez pour ouvrir
> Un `-` après le type replie le callout. Il s'ouvre au clic, sans
> JavaScript.

> [!question]+ Ouvert, mais repliable
> Un `+` le rend repliable et ouvert au départ.

## Surlignage et listes de tâches

Obsidian marque le texte avec `==deux signes égal==`, ce qui donne
==du texte surligné== une fois `markup.goldmark.extensions.extras.mark`
activé.

- [x] Écrire l'article dans Obsidian
- [x] Vérifier les liens dans l'aperçu
- [ ] Publier avec `hugo`

## Images

Avec les pièces jointes rangées dans `assets/img`, Obsidian écrit des liens
comme `../assets/img/capture%20ecran.png`. Le thème les envoie vers
`/img/...`, convertit le fichier en WebP et garde l'original pour le zoom.
Le `|400` après le texte alternatif fixe la largeur :

![En-têtes dans un client de messagerie|400](../assets/img/capture%20ecran.png "Une image de assets/img, large de 400 pixels")

## Liens entre articles

Sans les wikiliens, Obsidian écrit des liens relatifs vers les fichiers
Markdown. Ils mènent aux pages publiées :

* [Un article traduit](typography.fr.md), avec sa langue dans le nom du
  fichier
* [Une de ses sections](typography.fr.md#Listes), écrite comme le fait
  Obsidian
* [Une section de cet article](#Callouts)

## Ce qui ne marche pas

Les `[[wikiliens]]`, `![[intégrations]]` et `%%commentaires%%` n'ont pas
d'équivalent en Markdown : utilisez des liens relatifs, des liens d'image et
des `<!-- commentaires -->`.
