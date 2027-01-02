---
title: "psf2xbm(1)"
name: "psf2xbm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psf2xbm/"
description: "psf2xbm – convert a PC Screen Font file to an X-Window bitmap"
---

<p>psf2xbm – convert a PC Screen Font file to an X-Window bitmap</p> <h2>SYNOPSIS</h2>
<pre><code>psf2xbm [-across=columns] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>psf2xbm converts a font in the .PSF format to an X-Window bitmap showing all its characters, 32 (by default) to a line. This allows PSFs to be previewed easily - just pipe them to &quot;psf2xbm | xv -&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--across=columns</b></dt> 
<dd>Set the number of columns to display (32 by default). The count of rows will be derived from the count of columns.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xv/">xv</a>(1), vfont2ppm(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
