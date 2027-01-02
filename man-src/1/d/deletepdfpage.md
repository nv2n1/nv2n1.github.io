---
title: "deletepdfpage(1)"
name: "deletepdfpage"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deletepdfpage/"
description: "deletepdfpage – Remove one or more pages from a PDF"
---

<p>deletepdfpage – Remove one or more pages from a PDF</p> <h2>SYNOPSIS</h2>
<pre><code> deletepdfpage [options] infile.pdf &lt;pagenums&gt; [outfile.pdf]
 Options:
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version
 &lt;pagenums&gt; is a comma-separated list of page numbers.
      Ranges like '2-6' allowed in the list
      Example: 4-6,2,12,8-9</code></pre><h2>DESCRIPTION</h2>
<p>Remove the specified pages from a PDF document. This may fail for very complex, annotated PDF files, for example ones that Adobe Illustrator emits.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p>&quot;appendpdf&quot;</p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
