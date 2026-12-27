---
title: "Typography and Markdown"
date: 2026-11-30
author: "A. Martin"
description: "Every piece of Markdown the theme styles, on one page."
status: "This post is a reference sheet for the theme. It changes as the theme does."
categories: ["Meta"]
series: ["Using RFCish"]
tags: ["markdown", "typography", "theme"]
toc: true
---

## Text

Text is set in IBM Plex Mono, 72 columns wide, indented by three columns
like the body of an RFC. *Emphasis*, **strong emphasis** and `inline code`
keep their usual Markdown. With the extras of Goldmark enabled, so do
~~deleted~~ and ++inserted++ text, H~2~O and x^2^, and ==highlights==.
Emoji work with `enableEmoji`: :wave: :books:

A link to [RFC 7322](https://www.rfc-editor.org/rfc/rfc7322) opens in a new
tab, since it leaves the site.

## Headings

### Third level

#### Fourth level

##### Fifth level

###### Sixth level

Every level is numbered, and every heading has its "§" link.

## Lists

* An unordered list
  * with a nested item
* and a last item, long enough to wrap onto a second line, which then lines
  up after the marker

1. An ordered list
2. keeps its numbers
   1. down to a nested level

Term
: A definition list, for a glossary.

## Quotes and rules

> A plain quote, without a callout type, is marked by a thin bar on its
> left, as in a mail reply.

A horizontal rule separates two parts of a section:

---

## Footnotes

A footnote is numbered in the text[^1] and gathered at the end of the post,
in a "Footnotes" section, with a link back to where it was called.[^2]

[^1]: Like this one.
[^2]: Footnotes can hold `code` and [links](https://gohugo.io/) too.
