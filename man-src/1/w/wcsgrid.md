---
title: "wcsgrid(1)"
name: "wcsgrid"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wcsgrid/"
description: "wcsgrid – Extract FITS WCS keywords and plot graticule"
---

<p>wcsgrid – Extract FITS WCS keywords and plot graticule</p> <h2>SYNOPSIS</h2>
<pre><code>wcsgrid [-a&lt;alt&gt;] [-d&lt;pgdev&gt;] [-h&lt;hdu&gt;] [&lt;fitsfile&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>wcsgrid extracts the WCS keywords for an image from the specified FITS file and uses pgsbox() to plot a 2-D coordinate graticule for each alternate representation found.</p>
<p>The FITS file may be specified according to the syntax understood by cfitsio, for example &quot;file.fits.gz+1&quot; refers to the first extension (the second HDU) of a gzip'd FITS file. Use &quot;-&quot; or omit the file name for input from stdin.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>&lt;alt&gt;</dt> 
<dd>Plot a graticule only for the alternate representation specified (ignored if there is only one).</dd> 
<dt><b>-d</b>&lt;pgdev&gt;</dt> 
<dd>PGPLOT device type (default XWINDOW, use &quot;?&quot; for list).</dd> 
<dt><b>-h</b>&lt;hdu&gt;</dt> 
<dd>Move to HDU number (1-relative) which is expected to contain an image array. (Useful for input from stdin.)</dd>
</dl>
