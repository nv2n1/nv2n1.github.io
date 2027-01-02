---
title: "getpdfpageobject(1)"
name: "getpdfpageobject"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getpdfpageobject/"
description: "getpdfpageobject – Print the PDF page metadata"
---

<p>getpdfpageobject – Print the PDF page metadata</p> <h2>SYNOPSIS</h2>
<pre><code> getpdfpageobject [options] infile.pdf pagenum
 Options:
   -d --decode         uncompress any elements
   -c --content        show the page Contents field only
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the page metadata from the PDF. If &quot;--verbose&quot; is specified, the memory representation is dumped to STDOUT. Otherwise, the program silently returns success or emits a failure message to STDERR.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>getpdfpage</i></p>
<p><i>setpdfpage</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
