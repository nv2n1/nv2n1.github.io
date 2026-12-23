---

title: "dvipdf(1)"
name: "dvipdf"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvipdf/"
description: "dvipdf – Convert TeX DVI file to PDF using ghostscript and dvips"
---

<p>dvipdf – Convert TeX DVI file to PDF using ghostscript and dvips</p> <h2>SYNOPSIS</h2>
<pre><code>dvipdf [ options ] input.dvi [
    output.pdf ] ...</code></pre><h2>DESCRIPTION</h2>
<p>This script invokes <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) with the <b>-q</b> option, and pipes its output into <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1) with the following options:</p>
<p> <br/> <b>-q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite</b></p>
<p>as well as <b>-sOutputFile</b> and any options from the command-line.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gs/">gs</a></b>(1), <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1)</p> <h2>VERSION</h2>
<p>This document was last revised for Ghostscript version 10.04.0.</p> <h2>AUTHOR</h2>
<p>Artifex Software, Inc. are the primary maintainers of Ghostscript. This manpage by George Ferguson.</p>
