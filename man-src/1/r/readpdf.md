---
title: "readpdf(1)"
name: "readpdf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readpdf/"
description: "readpdf – Read a PDF document"
---

<p>readpdf – Read a PDF document</p> <h2>SYNOPSIS</h2>
<pre><code> readpdf [options] file.pdf
 Options:
   -d --decode         uncompress internal PDF components
   -p --pass           prompt for a user password if needed
   -v --verbose        print the internal representation of the PDF
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Read a PDF document into memory and, optionally, output it's internal representation. This is primarily useful for debugging, but it can also be a way to validate a PDF document.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>rewritepdf</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
