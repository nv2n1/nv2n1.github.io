---
title: "revertpdf(1)"
name: "revertpdf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-revertpdf/"
description: "revertpdf – Remove the last edits to a PDF document"
---

<p>revertpdf – Remove the last edits to a PDF document</p> <h2>SYNOPSIS</h2>
<pre><code> revertpdf [options] infile.pdf [outfile.pdf]
 Options:
   -c --count          just print the number of revisions and exits
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>PDF documents have the interesting feature that edits can be applied just to the end of the file without altering the original content. This makes it possible to recover previous versions of a document. This is only possible if the editor writes out an 'unoptimized' version of the PDF.</p>
<p>This program removes the last layer of edits from the PDF document. If there is just one revision, we emit a message and abort.</p>
<p>The &quot;--count&quot; option just prints the number of generations the document has endured and applies no changes.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
