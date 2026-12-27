---
title: "Margins, notes and references"
date: 2026-12-07
author: "A. Martin"
description: "Side notes, margin notes and references, in a post without the generated memo sections."
abstract: "Side notes and margin notes put remarks beside the text instead of below it. References follow the RFC style. This post also leaves out the Status of This Memo and Copyright Notice sections, with memo: false, and has neither category nor series: the header shows Null for both."
memo: false
tags: ["shortcodes", "theme"]
---

## Side notes

A side note is numbered in the text and set in the right margin on a wide
screen.{{< sidenote >}}Like this one. Below 1300 pixels, it unfolds under the line when its number is clicked.{{< /sidenote >}}
Numbers follow each other through the post.{{< sidenote >}}This is the second one.{{< /sidenote >}}

```markdown {title="Side note"}
A sentence.{{</* sidenote */>}}The note.{{</* /sidenote */>}}
```

## Margin notes

A margin note has no number, only a marker, `*` by default.{{< marginnote >}}A margin note with the default marker.{{< /marginnote >}}
The marker can be set for one note with `ind`.{{< marginnote ind="†" >}}A margin note marked with a dagger.{{< /marginnote >}}

```markdown {title="Margin notes"}
Text.{{</* marginnote */>}}With the default marker.{{</* /marginnote */>}}
Text.{{</* marginnote ind="†" */>}}With a dagger.{{</* /marginnote */>}}
```

> [!tip]
> `marginNoteInd` under `[params]` changes the default marker of the site.

## References

References are cited in the text with a plain link, as in
[[RFC7322]](#ref-rfc7322), and listed where the shortcode is, under their
label [[TUFTE]](#ref-tufte).

```markdown {title="A reference and its citation"}
See [[RFC7322]](#ref-rfc7322).

{{</* reference "RFC7322" */>}}Flanagan, H. and S. Ginoza, "RFC Style Guide", RFC 7322, September 2014.{{</* /reference */>}}
```

## Informative References

{{< reference "RFC7322" >}}Flanagan, H. and S. Ginoza, "RFC Style Guide", RFC 7322, DOI 10.17487/RFC7322, September 2014.{{< /reference >}}

{{< reference "TUFTE" >}}Liepmann, D., "Tufte CSS", <https://edwardtufte.github.io/tufte-css/>.{{< /reference >}}
