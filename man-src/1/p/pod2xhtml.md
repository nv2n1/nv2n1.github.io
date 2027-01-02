---
title: "pod2xhtml(1)"
name: "pod2xhtml"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2xhtml/"
description: "pod2xhtml – convert .pod files to .xhtml files"
---

<p>pod2xhtml – convert .pod files to .xhtml files</p> <h2>SYNOPSIS</h2>
<pre><code>    pod2xhtml [--help] [--infile INFILE] [--outfile OUTFILE] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Converts files from pod format (see perlpod) to XHTML format.</p> <h2>OPTIONS</h2>
<p>pod2xhtml takes the following arguments:</p>
<ul> <li>--help - display help</li> <li>--infile FILENAME - the input filename. STDIN is used otherwise</li> <li>--outfile FILENAME - the output filename. STDOUT is used otherwise</li> <li>--css URL - Stylesheet URL</li> <li>--index/--noindex - generate an index, or not. The default is to create an index.</li> <li>--toplink LINK TEXT - set text for &quot;back to top&quot; links. The default is 'Top'.</li>
</ul> <h2>BUGS</h2>
<p>See Pod::Xhtml for a list of known bugs in the translator.</p> <h2>AUTHOR</h2>
<p>P Kent &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2004. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p> <h2>SEE ALSO</h2>
<p>perlpod, Pod::Xhtml</p>
