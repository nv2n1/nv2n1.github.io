---
title: "stamppdf(1)"
name: "stamppdf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stamppdf/"
description: "stamppdf – Apply a mark to each page of a PDF"
---

<p>stamppdf – Apply a mark to each page of a PDF</p> <h2>SYNOPSIS</h2>
<pre><code> stamppdf [options] infile.pdf stamp.pdf [outfile.pdf]
 Options:
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Add the contents of &quot;stamp.pdf&quot; page 1 to each page of &quot;infile.pdf&quot;. If the two PDFs have different page sizes, this likely won't work very well.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
