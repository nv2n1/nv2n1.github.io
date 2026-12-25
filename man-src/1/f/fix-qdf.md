---

title: "fix-qdf(1)"
name: "fix-qdf"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fix-qdf/"
description: "fix-qdf – repair PDF files in QDF form after editing"
---

<p>fix-qdf – repair PDF files in QDF form after editing</p> <h2>SYNOPSIS</h2>
<pre><code>fix-qdf [infilename [outfilename]]</code></pre><h2>DESCRIPTION</h2>
<p>The fix-qdf program is part of the qpdf package. With no arguments, fix-qdf reads from standard input and writes to standard output. With one argument, it reads from that file and writes to standard output.</p>
<p>The fix-qdf program reads a PDF file in QDF form and writes out the same file with stream lengths, cross-reference table entries, and object stream offset tables regenerated.</p>
<p>For details about fix-qdf and about PDF files in QDF mode, please see the qpdf manual, which can be found at https://qpdf.readthedocs.io.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-qpdf/">qpdf</a>(1)</p>
