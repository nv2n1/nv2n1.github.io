---
title: "getpdffontobject(1)"
name: "getpdffontobject"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getpdffontobject/"
description: "getpdffontobject – Print the PDF form field names"
---

<p>getpdffontobject – Print the PDF form field names</p> <h2>SYNOPSIS</h2>
<pre><code> getpdffontobject [options] infile.pdf pagenum fontname
 Options:
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the font metadata from the PDF. If &quot;--verbose&quot; is specified, the memory representation is dumped to STDOUT. Otherwise, the program silently returns success or emits a failure message to STDERR.</p>
<p>The leading &quot;/&quot; on the &quot;fontname&quot; argument is optional.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
