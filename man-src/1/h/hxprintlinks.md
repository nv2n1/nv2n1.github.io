---
title: "hxprintlinks(1)"
name: "hxprintlinks"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxprintlinks/"
description: "hxprintlinks – add a numbered list of links at the end of an HTML file"
---

<p>hxprintlinks – add a numbered list of links at the end of an HTML file</p> <h2>SYNOPSIS</h2>
<pre><code>hxprintlinks [ -b base ] file-or-URL</code></pre><h2>DESCRIPTION</h2>
<p><b>hxprintlinks</b> adds a numbered list of all URLs (links) found in the file to the end of the HTML file.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-b</b><i> base</i></dt> 
<dd>Make the URLs in the list absolute, using <i>base</i> as the base URL.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file-or-URL</i></dt> 
<dd>The file to work on. If the argument is absent, or if it is - (a single dash), the document is read from the standard input.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hxcopy</b>(1)</p> <h2>BUGS</h2>
<p>The option <b>-b</b> is probably of limited use. It makes the links in the generated list absolute, but doesn't change the other links. For a more flexible solution, use <b>hxcopy</b>(1) on the output of <b>hxprintlinks</b>. E.g., instead of</p>

<pre>hxprintlinks -b http://example.org/base/ myfile.html
</pre>
<p>use</p>

<pre>hxprintlinks myfile.html | hxcopy -i http://example.org/base -o .
</pre>
