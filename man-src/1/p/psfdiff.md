---
title: "psfdiff(1)"
name: "psfdiff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psfdiff/"
description: "psfdiff – visually compare two PC Screen Font files"
---

<p>psfdiff – visually compare two PC Screen Font files</p> <h2>SYNOPSIS</h2>
<pre><code>psfdiff [-across=columns] INPUTFILE1 INPUTFILE2 [OUTPUTFILE]</code></pre><h2>DESCRIPTION</h2>
<p>psfdiff compares two fonts in the .PSF format by creating a bitmap in the PPM format, with one font overlaid on the other. This allows a straightforward visual comparison, for example by piping the result of psfdiff to &quot;xv -&quot;.</p>
<p>Differences are shown in colour. Pixels that are the same in both fonts are drawn in blue, pixels only present in the first font are shown in red, and pixels only present in the second font are shown in green.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--across=columns</b></dt> 
<dd>Set the number of columns to display (32 by default). The count of rows will be derived from the count of columns.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xv/">xv</a>(1), psf2xbm(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
