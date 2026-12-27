---
title: "Writing posts in Obsidian"
date: 2026-11-09
author: "A. Martin"
description: "Callouts, highlights, task lists, image sizes and links between notes, as Obsidian writes them."
categories: ["Meta"]
series: ["Using RFCish"]
tags: ["obsidian", "markdown", "theme"]
toc: true
---

## Introduction

RFCish reads the Markdown that Obsidian writes, as long as it has a plain
Markdown equivalent. Open the Hugo site folder as an Obsidian vault and
posts can be written, linked and illustrated there, then published as they
are.

## Callouts

Callouts become framed asides, labelled like the "Note:" paragraphs of an
RFC.

> [!note]
> A plain note. The label comes from the type, translated with the post.

> [!tip] Keep one idea per callout
> A title after the type replaces the label.

> [!warning]
> Warnings, cautions and dangers get a solid frame instead of a dashed one.

> [!danger] Do not run this on a production server
> Use them sparingly, so they keep their weight.

> [!example]- Folded: click to open
> A `-` after the type folds the callout. It opens on click, without
> JavaScript.

> [!question]+ Open, but foldable
> A `+` makes it foldable and open at first.

Other types are recognised too: `info`, `important`, `caution`, `abstract`,
`todo`, `success`, `failure`, `bug` and `quote`.

## Highlights and task lists

Obsidian marks text with `==double equal signs==`, which gives
==highlighted text== once `markup.goldmark.extensions.extras.mark` is
enabled.

Task lists keep their state:

- [x] Write the post in Obsidian
- [x] Check the links in the preview
- [ ] Publish with `hugo`

## Images

With "Default location for new attachments" set to `assets/img`, Obsidian
writes links such as `../assets/img/capture%20ecran.png`. The theme maps
them to `/img/...`, converts the file to WebP and keeps the original for the
zoom. The `|400` after the alt text sets the width, as in Obsidian:

![Mail client headers|400](../assets/img/capture%20ecran.png "An image of assets/img, 400 pixels wide")

## Links between posts

With "Use [[Wikilinks]]" turned off, Obsidian writes relative links to the
Markdown files. They lead to the published pages:

* [A page bundle](email-authentication/index.md)
* [A heading in it](email-authentication/index.md#Figures), written as
  Obsidian does
* [A translated post](typography.en.md), with its language in the file name
* [A heading of this post](#Callouts)

## What does not work

`[[wikilinks]]`, `![[embeds]]` and `%%comments%%` have no Markdown
equivalent: use relative links, image links and `<!-- comments -->`. The
Obsidian `aliases` property means redirects to Hugo: rename or remove it.
