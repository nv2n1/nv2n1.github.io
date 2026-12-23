---

title: "ps2ascii(1)"
name: "ps2ascii"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ps2ascii/"
description: "ps2ascii – Ghostscript translator from PostScript or PDF to text"
---

<p>ps2ascii – Ghostscript translator from PostScript or PDF to text</p> <h2>SYNOPSIS</h2>
<pre><code>ps2ascii [ input.ps [ output.txt ] ]
  
  ps2ascii input.pdf [ output.txt ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ps2ascii</b> uses <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1) to extract text from <b>PostScript</b>(tm) or Adobe <b>Portable Document Format</b> (PDF) files. If no files are specified on the command line, <b>gs</b> reads from standard input. If no output file is specified, the ASCII text is written to standard output.</p>
<p>The old <b>ps2ascii.ps</b> program was deprecated and removed some years ago, the scripts now use the <b>txtwrite</b> device to extract text from the input. This does a generally better job than the old PostScript program and can extract Unicode not just ASCII. However it no longer supports the <b>COMPLEX</b> feature.</p>
 <h2>SEE ALSO</h2>
<p>Further documentation on the txtwrite device can be found at https://ghostscript.readthedocs.io/en/latest/Devices.html#text-output</p>
 <h2>VERSION</h2>
<p>This document was last revised for Ghostscript version 10.04.0.</p> <h2>AUTHOR</h2>
<p>Artifex Software, Inc. are the primary maintainers of Ghostscript. David M. Jones &lt;dmjones@theory.lcs.mit.edu&gt; made substantial improvements to <b>ps2ascii</b>.</p>
