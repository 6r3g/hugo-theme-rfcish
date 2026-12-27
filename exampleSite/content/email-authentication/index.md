---
title: "DKIM, SPF and DMARC on one page"
date: 2026-11-16
author: "A. Martin"
description: "How a receiver checks a message, with figures, tables and references."
abstract: "A receiving server checks three things before it trusts a message: the path it came by (SPF), a signature over its content (DKIM) and the policy of the sending domain (DMARC). This post shows the records involved, as figures, tables and references in the style of an RFC."
categories: ["Email"]
series: ["Email security"]
tags: ["dkim", "spf", "dmarc", "dns"]
toc: true
---

## Introduction

This post is a page bundle: a folder with an `index.md` and its images,
which stay next to the text. It shows the figures of the theme on a real
subject.{{< sidenote >}}The records below use example.org and the selector s2026: replace both with your own.{{< /sidenote >}}

Email authentication rests on three records published in the DNS of the
sending domain [[RFC7208]](#ref-rfc7208) [[RFC6376]](#ref-rfc6376)
[[RFC7489]](#ref-rfc7489).

## Figures

### Diagrams

An SVG image is treated as a diagram: black lines on a transparent
background, inverted in dark mode. Its title becomes the caption of a
numbered figure.

![Signing and verification flow](diagram.svg "DKIM signing and verification")

### Images

Other images are framed as photos and converted to WebP. Click on one to
enlarge it, anywhere to close it: the zoom is a `:target` overlay, without
JavaScript.

![Authentication-Results header in a mail client](screenshot.png "Verification result on the receiving side")

### Code blocks

A code block with a title becomes a numbered figure too:

```text {title="TXT records of example.org"}
example.org.                  IN TXT "v=spf1 mx include:_spf.example.net -all"
s2026._domainkey.example.org. IN TXT ( "v=DKIM1; k=rsa; "
                                       "p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKC..." )
_dmarc.example.org.           IN TXT "v=DMARC1; p=quarantine; rua=mailto:dmarc@example.org"
```

Without a title, it stays a plain block, framed all the same:

```sh
# Check that the DKIM key is published (expect "v=DKIM1; ...")
selector="s2026"
dig +short TXT "${selector}._domainkey.example.org" | head -n 1
```

## Tables

Tables are drawn as ASCII grids and span the text width, whatever their
number of columns.

| Check | Record | Result |
|---|---|---|
| SPF | `example.org` TXT | `pass`, `fail`, `softfail`, `neutral` |
| DKIM | `s2026._domainkey` TXT | `pass`, `fail`, `temperror` |
| DMARC | `_dmarc` TXT | `pass` when SPF or DKIM passes and is aligned |

A long word in the last column breaks inside its cell instead of widening
the page:

| Tag | Value |
|---|---|
| `p` | `MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAx3Ql0dhAnF1zZ` |
| `rua` | `mailto:dmarc-reports@reports.example.org` |

## Lists

* Lists use the "*" marker of RFCXML v3.
* Long items wrap with a hanging indent, so the text lines up after the
  marker instead of under it, which keeps a long item easy to read.

1. Publish SPF and DKIM.
2. Publish DMARC with `p=none` and read the reports.
3. Move to `p=quarantine`, then to `p=reject`.

## References

### Normative References

{{< reference "RFC6376" >}}Crocker, D., Ed., Hansen, T., Ed., and M. Kucherawy, Ed., "DomainKeys Identified Mail (DKIM) Signatures", STD 76, RFC 6376, September 2011.{{< /reference >}}

{{< reference "RFC7208" >}}Kitterman, S., "Sender Policy Framework (SPF) for Authorizing Use of Domains in Email, Version 1", RFC 7208, April 2014.{{< /reference >}}

{{< reference "RFC7489" >}}Kucherawy, M., Ed. and E. Zwicky, Ed., "Domain-based Message Authentication, Reporting, and Conformance (DMARC)", RFC 7489, March 2015.{{< /reference >}}
