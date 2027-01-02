---
title: "vfont2txt(1)"
name: "vfont2txt"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfont2txt/"
description: "vfont2txt – convert a BSD vfont file to text"
---

<p>vfont2txt – convert a BSD vfont file to text</p> <h2>SYNOPSIS</h2>
<pre><code>vfont2txt [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>vfont2txt converts a font in the vfont(5) format to a human-readable textual format. The resulting file can be edited manually and later converted back using txt2vfont(1).</p>
<p>The file format used is as documented under txt2vfont(1). When character bitmaps are output, the location of the baseline point is marked with an 'O' (blank) or '@' (dot) character, with '=' marking the horizontal position of the baseline and '|' the corresponding vertical. When the file is parsed by txt2vfont(1) the location of the 'O' or '@' (if present) will be checked against the 'Left' and 'Up' values that locate the baseline point, and a warning issued if they differ.</p>
<p>The header of the file will include three purely notational fields: <i>BitmapLength</i> , <i>MaxWidth</i> and <i>MaxHeight</i></p> <h2>SEE ALSO</h2>
<p>txt2vfont(1), psf2txt(1) txt2psf(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
