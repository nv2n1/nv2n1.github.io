---

title: "ps2pdfwr(1)"
name: "ps2pdfwr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ps2pdfwr/"
description: "ps2pdfwr – Convert PostScript to PDF without specifying CompatibilityLevel, using ghostscript"
---

<p>ps2pdfwr – Convert PostScript to PDF without specifying CompatibilityLevel, using ghostscript</p> <h2>SYNOPSIS</h2>
<pre><code>ps2pdfwr [options...] {input.[e]ps|-} [output.pdf|-]</code></pre><h2>DESCRIPTION</h2>
<p>This wrapper script invokes <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1) with following arguments</p>
<p> <br/> <b>-q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite</b></p>
<p>as well as the appropriate <b>-dOutputFile</b> argument, all preceded and followed by any command-line arguments. Finally, the security option <b>-dSAFER</b> is prepended before all the other options (This is now redundant as &quot;SAFER&quot; is now the default, but the option does no harm).</p>
<p>The version-specific <b>ps2pdf</b> scripts all invoke this one with the addition of the respective compatibility level option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gs/">gs</a></b>(1), <b><a href="/docs/linux/man/1-ps2pdf/">ps2pdf</a></b>(1)</p> <h2>VERSION</h2>
<p>This document was last revised for Ghostscript version 10.04.0.</p> <h2>AUTHOR</h2>
<p>Artifex Software, Inc. are the primary maintainers of Ghostscript. This manpage by George Ferguson.</p>
