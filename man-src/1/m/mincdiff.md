---
title: "mincdiff(1)"
name: "mincdiff"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincdiff/"
description: "mincdiff – report differences between minc files"
---

<p>mincdiff – report differences between minc files</p> <h2>SYNOPSIS</h2>
<pre><code>mincdiff [-header|-body] [-l] [diff options] file1 file2</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mincdiff</i> shell script compares two minc files by running <b><a href="/docs/linux/man/1-diff/">diff</a>(1)</b> on the headers of the two minc files, and <b><a href="/docs/linux/man/1-cmp/">cmp</a>(1)</b> on the image variable. You can view only the header differences using <b>-header</b> or only the body (image variable) differences using <b>-body</b>. The option <b>-l</b> is passed on to <b>cmp</b> of the image variable. Any unrecognized options (e.g. -u) are passed verbatim to the <b>diff</b> of the headers.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-header</b> Compare only the headers of the two files.</dt> 
 
<dt><b>-body</b> Compare only the image data of the two files.</dt> 
 
<dt><b>-l</b> Print the byte offset in decimal and the byte value in octal</dt> 
<dd>for each difference encountered in the image variable.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1993 by Peter Neelin</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-diff/">diff</a></i>(1), <i><a href="/docs/linux/man/1-cmp/">cmp</a></i>(1).</p>
