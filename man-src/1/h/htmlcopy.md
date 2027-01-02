---
title: "htmlcopy(1)"
name: "htmlcopy"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htmlcopy/"
description: "htmlcopy – Copy a HTML file without breaking links."
---

<p>htmlcopy -- Copy a HTML file without breaking links.</p> <h2>SYNOPSIS</h2>
<pre><code> htmlcopy [OPTION] {SOURCE | -} [DESTINATION]</code></pre><h2>DESCRIPTION</h2>
<p>htmlcopy a source HTML file into DESTINATION. If the HTML file have links to images, other HTML files, javascripts and cascading style sheets, htmlcopy changing link path in the HTML file to keep the link destination.</p>
<p>When DESTINATION is omitted, the modified HTML is written in the standard output. Also it is assumed that output location is the current working directory.</p>
<p>SOURCE and DESTINATION should be cleanuped pathes. For example, a verbose path like '/aa/bb/../cc' may cause converting links wrongly. This is a limitaion of the URI module's rel method. To cleanup pathes, Cwd::realpath is useful.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print a brief help message and exits.</dd> 
<dt>-m, --man</dt> 
<dd>Prints the manual page and exits.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tetsuro KURITA &lt;tkurita@mac.com&gt;</p>
