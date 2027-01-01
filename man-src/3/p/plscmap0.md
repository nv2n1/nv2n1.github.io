---
title: "plscmap0(3)"
name: "plscmap0"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscmap0/"
description: "plscmap0 – Set cmap0 colors by 8-bit RGB values"
---

<p><b>plscmap0</b> - Set cmap0 colors by 8-bit RGB values</p> <h2>SYNOPSIS</h2>
<pre><code>plscmap0(r, g, b, ncol0)</code></pre><h2>DESCRIPTION</h2>
<p>Set cmap0 colors using 8-bit RGB values (see the PLplot documentation). This sets the entire color map -- only as many colors as specified will be allocated.</p>
<p>Redacted form: <b>plscmap0(r, g, b)</b></p>
<p>This function is used in examples 2 and 24.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>r</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing unsigned 8-bit integers (0-255) representing the degree of red in the color.</dd> 
<dt><i>g</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing unsigned 8-bit integers (0-255) representing the degree of green in the color.</dd> 
<dt><i>b</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing unsigned 8-bit integers (0-255) representing the degree of blue in the color.</dd> 
<dt><i>ncol0</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of items in the <i>r</i>, <i>g</i>, and <i>b</i> vectors.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
