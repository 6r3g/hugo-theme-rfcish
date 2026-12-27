---
title: "Bienvenue dans RFCish"
date: 2026-11-02
author: "A. Martin"
description: "Ce que le thème emprunte aux RFC, et comment un article est composé."
abstract: "RFCish donne à un blog Hugo l'allure d'une RFC en texte brut : un bloc d'en-tête, un résumé, des sections numérotées et des cadres ASCII. Cet article passe en revue les parties d'un article et le front matter qui les règle."
categories: ["Meta"]
series: ["Using RFCish"]
tags: ["hugo", "rfc", "theme"]
toc: true
---

## Introduction

Les RFC sont écrites pour le texte brut : 72 colonnes, une police à chasse
fixe, des sections numérotées et un bloc d'en-tête qui dit au lecteur où en
est le document. RFCish garde cette structure et laisse le navigateur faire
le reste : liens, figures qui s'agrandissent, mode sombre et mise en page
qui tient sur un téléphone.

Cet article existe aussi en anglais : le lien se trouve dans le bloc
d'en-tête, sur la ligne « Aussi en ». Un article sans traduction y affiche
« Null ».

## Le bloc d'en-tête

Le bloc d'en-tête répond aux premières questions du lecteur d'une RFC :

* Statut : PUBLIÉ, ou BROUILLON pour un brouillon.
* Aussi en : les autres langues de l'article.
* Catégorie, en face de la série à droite, avec l'auteur et la date.

Les tags suivent le titre, sous forme de liens `#tag`. Ils remplissent aussi
la balise `<meta name="keywords">` de la page.

## Le front matter d'un article

```yaml {title="Front matter de cet article"}
title: "Bienvenue dans RFCish"
date: 2026-11-02
author: "A. Martin"
description: "Ce que le thème emprunte aux RFC, et comment un article est composé."
abstract: "RFCish donne à un blog Hugo l'allure d'une RFC en texte brut : ..."
categories: ["Meta"]
series: ["Using RFCish"]
tags: ["hugo", "rfc", "theme"]
toc: true
```

`abstract` devient la section Résumé ; à défaut, la description est
utilisée. Les sections « Statut de ce mémo » et « Notice de copyright » sont
générées ; `memo: false` les retire.

### Ce qui reste hors des listes

| Clé | Effet |
|---|---|
| `draft: true` | Construit seulement avec `hugo server -D`, statut BROUILLON |
| `hidden: true` | Publié, mais absent des listes : on y accède par son lien |
| `layout: about` | Page autonome, texte seul, comme [À propos](../about/) |

## Sections et table des matières

Les sections sont numérotées par le thème : écrivez `## Titre` et le numéro
suit. Survolez un titre pour voir son lien « § ». Avec `toc: true`, la table
des matières les liste avec des points de conduite, comme dans une RFC.

### Troisième niveau

La numérotation descend jusqu'au sixième niveau (`1.2.3.4.5.`), même si une
RFC dépasse rarement le troisième.

## Suite de la série

L'article suivant, [Écrire dans Obsidian](../writing-in-obsidian/), montre
le Markdown que comprend le thème.
