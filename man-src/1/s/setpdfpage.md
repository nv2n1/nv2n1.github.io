---
title: "setpdfpage(1)"
name: "setpdfpage"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setpdfpage/"
description: "setpdfpage – Replace a page of PDF layout"
---

<p>setpdfpage – Replace a page of PDF layout</p> <h2>SYNOPSIS</h2>
<pre><code> setpdfpage [options] infile.pdf page.txt pagenum [outfile.pdf]
 Options:
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Assign the specified ASCII file to be the page content for the PDF page indicated. The existing page layout is discarded.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>getpdfpage</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
