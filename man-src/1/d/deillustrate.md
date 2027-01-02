---
title: "deillustrate(1)"
name: "deillustrate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deillustrate/"
description: "deillustrate – Remove Adobe Illustrator metadata from a PDF file"
---

<p>deillustrate – Remove Adobe Illustrator metadata from a PDF file</p> <h2>SYNOPSIS</h2>
<pre><code> deillustrate [options] infile.pdf [outfile.pdf]\n";
 Options:
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Adobe Illustrator has a very handy feature that allows an author to embed special metadata in a PDF that allows Illustrator to reopen the file fully editable. However, this extra data does increase the size of the PDF unnecessarily if no further editing is expected, as is the case for most PDFs that will be distributed on the web. Depending on the PDF, this can dramatically reduce the file size.</p>
<p>This program uses a few heuristics to find and delete the Illustrator-specific data. This program also removes embedded thumbnail representations of the PDF for further byte savings.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
