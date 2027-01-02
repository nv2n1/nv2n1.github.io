---
title: "changepagestring(1)"
name: "changepagestring"
section: "1"
letter: "c"
url: "/docs/linux/man/1-changepagestring/"
description: "changepagestring – Search and replace in all PDF pages"
---

<p>changepagestring – Search and replace in all PDF pages</p> <h2>SYNOPSIS</h2>
<pre><code> changepagestring [options] infile.pdf search-regex replace-str [outfile.pdf]
 Options:
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Searches through all pages of a PDF file for instances of &quot;search-regex&quot; and inserts &quot;replace-str&quot;. The regex should be a form that Perl understands. Note that this does not change the PDF metadata like forms and annotation. To change metadata, use instead <i>changepdfstring</i>.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>changepdfstring</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
