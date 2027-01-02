---
title: "birdfont-import(1)"
name: "birdfont-import"
section: "1"
letter: "b"
url: "/docs/linux/man/1-birdfont-import/"
description: "birdfont-import – Create a font from SVG files"
---

<p>birdfont-import – Create a font from SVG files</p> <h2>SYNOPSIS</h2>
<pre><code>birdfont-import birdfont-file svg-files ...</code></pre><h2>DESCRIPTION</h2>
<p>birdfont-import birdfont-import will generate a birdfont file from a set of SVG images. The command assumes that the file name denotes either a single character or a Unicode value on the form U+XX where XX is the Unicode number in hexadecimal format.</p>
<p>A drawing saved as &quot;a.svg&quot; will be added to the glyph &quot;a&quot; when you run: birdfont-import typeface.bf a.svg</p>
<p>A drawing saved as &quot;U+62.svg&quot; will be added to &quot;b&quot; when you run: birdfont-import typeface.bf U+62.svg</p>
<p>See also birdfont-export for creating SVG, EOT and TTF fonts from the birdfont file.</p>
 <h2>AUTHOR</h2>
<p>Johan Mattsson</p>
