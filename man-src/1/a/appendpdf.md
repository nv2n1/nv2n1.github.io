---
title: "appendpdf(1)"
name: "appendpdf"
section: "1"
letter: "a"
url: "/docs/linux/man/1-appendpdf/"
description: "appendpdf – Append one PDF to another"
---

<p>appendpdf – Append one PDF to another</p> <h2>SYNOPSIS</h2>
<pre><code> appendpdf [options] file1.pdf file2.pdf [outfile.pdf]
 Options:
   -p --prepend        prepend the document instead of appending it
   -f --forms          wipe all forms and annotations from the PDF
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Copy the contents of &quot;file2.pdf&quot; to the end of &quot;file1.pdf&quot;. This may break complex PDFs which include forms, so the &quot;--forms&quot; option is provided to eliminate those elements from the resulting PDF.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>deletepdfpage</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
