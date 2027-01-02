---
title: "getpdftext(1)"
name: "getpdftext"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getpdftext/"
description: "getpdftext – Extracts and print the text from one or more PDF pages"
---

<p>getpdftext – Extracts and print the text from one or more PDF pages</p> <h2>SYNOPSIS</h2>
<pre><code> getpdftext [options] infile.pdf [&lt;pagenums&gt;]
 Options:
   -c --check          just validates the page instead of printing it
   -g --geometry       just computes geometry, prints nothing
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version
 &lt;pagenums&gt; is a comma-separated list of page numbers.
      Ranges like '2-6' allowed in the list
      Example: 4-6,2,12,8-9</code></pre><h2>DESCRIPTION</h2>
<p>Extracts all of the text from the specified PDF page(s) and prints them to STDOUT. If no pages are specified, all pages are processed.</p>
<p>The &quot;--check&quot; and &quot;--geometry&quot; modes are distinctly different. They are used primarily for debugging.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>renderpdf</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
