---
title: "Typographie et Markdown"
date: 2026-11-30
author: "A. Martin"
description: "Tout le Markdown que met en forme le thème, sur une seule page."
status: "Cet article est une fiche de référence du thème. Il évolue avec lui."
categories: ["Meta"]
series: ["Using RFCish"]
tags: ["markdown", "typography", "theme"]
toc: true
---

## Texte

Le texte est composé en IBM Plex Mono, sur 72 colonnes, en retrait de trois
colonnes comme le corps d'une RFC. *L'italique*, **le gras** et le `code`
gardent leur Markdown habituel. Avec les extras de Goldmark, on a aussi
~~le texte barré~~, ++le texte inséré++, H~2~O, x^2^ et ==le surlignage==.
Les emoji marchent avec `enableEmoji` : :wave: :books:

## Titres

### Troisième niveau

#### Quatrième niveau

##### Cinquième niveau

###### Sixième niveau

Chaque niveau est numéroté et a son lien « § ».

## Listes

* Une liste à puces
  * avec un élément imbriqué
* et un dernier élément, assez long pour passer à la ligne, qui s'aligne
  alors après la puce

1. Une liste numérotée
2. garde ses numéros

Terme
: Une liste de définitions, pour un glossaire.

## Citations et filets

> Une citation simple, sans type de callout, est marquée d'un filet à
> gauche, comme dans la réponse à un courriel.

---

## Notes de bas de page

Une note est numérotée dans le texte[^1] et regroupée en fin d'article, dans
une section « Notes de bas de page », avec un lien de retour.[^2]

[^1]: Comme celle-ci.
[^2]: Une note peut contenir du `code` et des [liens](https://gohugo.io/).
