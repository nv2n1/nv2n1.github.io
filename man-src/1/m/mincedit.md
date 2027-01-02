---
title: "mincedit(1)"
name: "mincedit"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincedit/"
description: "mincedit – edit a MINC file header"
---

<p>mincedit – edit a MINC file header</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincedit mincfile [editor]</code></pre><h2>DESCRIPTION</h2>
<p><b>mincedit</b> converts the MINC file header to a text version which you can edit in your favourite editor. If any changes are made, the MINC file is regenerated and the image data is copied. The header is presented in netCDF's common data form language (CDL).</p>

<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin and Andrew Janke</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 1993 by Peter Neelin rewrite 2008 Andrew Janke - a.janke@gmail.com</p>
 <h2>SEE ALSO</h2>
<p><i>mincdump</i>(1),<i>mincgen</i>(1)</p>
