---
title: "pdfstamp(1)"
name: "pdfstamp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfstamp/"
description: "pdfstamp.plx – Adds the given text in a given fonts, size to all pages at given location"
---

<p>pdfstamp.plx – Adds the given text in a given fonts, size to all pages <br/> at given location</p> <h2>DESCRIPTION</h2>
<p>Adds the given string to the infile .pdf file at the given location, <br/> font and size.</p> <h2>SYNOPSIS</h2>
<pre><code>    pdfstamp [-f font] [-l locx,locy] [-s size] infile string
    -f font     Font name from the standard fonts [Helvetica]
    -l locx,locy    Location in points from bottom left of page [0,0]
    -s size     Font size to print at             [11]
    -t ttfile   TrueType font file to use (instead of -f)</code></pre>
