---

title: "pdf2ps(1)"
name: "pdf2ps"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdf2ps/"
description: "pdf2ps – Ghostscript PDF to PostScript translator"
---

<p>pdf2ps – Ghostscript PDF to PostScript translator</p> <h2>SYNOPSIS</h2>
<pre><code>pdf2ps [ options ] input.pdf [output.ps]</code></pre><h2>DESCRIPTION</h2>
<p><b>pdf2ps</b> uses <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1) to convert the Adobe <b>Portable Document</b> <b>Format</b> (PDF) file &quot;input.pdf&quot; to <b>PostScript</b>(tm) in &quot;output.ps&quot;. Normally the output is allowed to use PostScript Level 2 (but not PostScript LanguageLevel 3) constructs; the <b>-dLanguageLevel=1</b> option restricts the output to Level 1, while <b>-dLanguageLevel=3</b> allows using LanguageLevel 3 in the output.</p> <h2>FILES</h2>
<p>Run &quot;<b>gs -h</b>&quot; to find the location of Ghostscript documentation on your system, from which you can get more details.</p> <h2>VERSION</h2>
<p>This document was last revised for Ghostscript version 10.04.0.</p> <h2>AUTHOR</h2>
<p>Artifex Software, Inc. are the primary maintainers of Ghostscript.</p>
