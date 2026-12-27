---
title: "Welcome to RFCish"
date: 2026-11-02
author: "A. Martin"
description: "What the theme draws from RFCs, and how a post is laid out."
abstract: "RFCish gives a Hugo blog the look of a plain-text RFC: a header block, an Abstract, numbered sections and ASCII frames. This post walks through the parts of a post and the front matter that controls them."
categories: ["Meta"]
series: ["Using RFCish"]
tags: ["hugo", "rfc", "theme"]
toc: true
---

## Introduction

RFCs are written for plain text: 72 columns, a fixed-width font, numbered
sections and a header block that tells the reader where the document stands.
RFCish keeps that structure and lets the browser do the rest: links,
figures that zoom, a dark mode and a layout that holds on a phone.

This post is also available in French: the link sits in the header block,
under "Also in". A post without a translation shows "Null" there instead.

## The header block

The header block answers the questions a reader of an RFC asks first:

* Status: PUBLISHED, or DRAFT for a draft.
* Also in: the other languages of the post.
* Category, facing the series on the right, with the author and the date.

The tags follow the title, as `#tag` links. They also fill the
`<meta name="keywords">` tag of the page.

## The front matter of a post

```yaml {title="Front matter of this post"}
title: "Welcome to RFCish"
date: 2026-11-02
author: "A. Martin"
description: "What the theme draws from RFCs, and how a post is laid out."
abstract: "RFCish gives a Hugo blog the look of a plain-text RFC: ..."
categories: ["Meta"]
series: ["Using RFCish"]
tags: ["hugo", "rfc", "theme"]
toc: true
```

The `abstract` becomes the Abstract section. Without it, the description is
used. The "Status of This Memo" and "Copyright Notice" sections are
generated; `memo: false` leaves them out, as in
[Margins, notes and references](../margins-and-references/).

### What is left out

Two front matter keys keep a post out of the lists:

| Key | Effect |
|---|---|
| `draft: true` | Built only with `hugo server -D`, status DRAFT |
| `hidden: true` | Published, but listed nowhere: reach it by its link |
| `layout: about` | A standalone page, text only, like [About](../about/) |

The [colophon](../colophon/) is such a hidden page.

## Sections and the table of contents

Sections are numbered by the theme, not by the author: write `## Title`
and the number comes with it. Hover a heading to see its "§" link. With
`toc: true`, the table of contents lists them with dotted leaders, as in an
RFC.

### Third level

Numbers go down to the sixth level (`1.2.3.4.5.`), though an RFC rarely
needs more than three.

## Next in the series

The next post of the series, [Writing posts in Obsidian](../writing-in-obsidian/),
shows the Markdown the theme understands.
