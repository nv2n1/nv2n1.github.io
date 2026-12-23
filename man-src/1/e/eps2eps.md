---

title: "eps2eps(1)"
name: "eps2eps"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eps2eps/"
description: "ps2ps, eps2eps – Ghostscript PostScript \"distiller\""
---

<p>ps2ps, eps2eps – Ghostscript PostScript &quot;distiller&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>ps2ps [ options ] input output.ps
  
  eps2eps [ options ] input output.eps</code></pre><h2>DESCRIPTION</h2>
<p><b>ps2ps</b> uses <i><a href="/docs/linux/man/1-gs/">gs</a></i>(1) to convert <b>PostScript</b>(tm) or <b>PDF</b>(tm) file &quot;input&quot; to simpler, normalized and (usually) faster PostScript in &quot;output.ps&quot;. The output is level 2 DSC 3.0 conforming PostScript.</p>
<p><b>eps2eps</b> performs the equivalent optimization, creating Encapsulated PostScript (EPS) files. NB, despite the name, the input need not be an EPS file, PostScript or indeed PDF files are equally acceptable.</p>
<p>Both accept any general Ghostscript command line options, and options specific to the ps2write and eps2write devices.</p> <h2>FILES</h2>
<p>Run &quot;<b>gs -h</b>&quot; to find the location of Ghostscript documentation on your system, from which you can get more details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ps2pdf/">ps2pdf</a></b>(1), <b><a href="/docs/linux/man/1-ps2ascii/">ps2ascii</a></b>(1), <b><a href="/docs/linux/man/1-ps2epsi/">ps2epsi</a></b>(1)</p> <h2>VERSION</h2>
<p>This document was last revised for Ghostscript version 10.04.0.</p> <h2>AUTHOR</h2>
<p>Artifex Software, Inc. are the primary maintainers of Ghostscript.</p>
