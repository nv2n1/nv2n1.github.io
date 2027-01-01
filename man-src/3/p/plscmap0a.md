---
title: "plscmap0a(3)"
name: "plscmap0a"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscmap0a/"
description: "plscmap0a – Set cmap0 colors by 8-bit RGB values and PLFLT alpha transparency value"
---

<p><b>plscmap0a</b> - Set cmap0 colors by 8-bit RGB values and PLFLT alpha transparency value</p> <h2>SYNOPSIS</h2>
<pre><code>plscmap0a(r, g, b, alpha, ncol0)</code></pre><h2>DESCRIPTION</h2>
<p>Set cmap0 colors using 8-bit RGB values (see the PLplot documentation) and PLFLT alpha transparency value. This sets the entire color map -- only as many colors as specified will be allocated.</p>
<p>Redacted form: <b>plscmap0a(r, g, b, alpha)</b></p>
<p>This function is used in examples 30.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>r</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing unsigned 8-bit integers (0-255) representing the degree of red in the color.</dd> 
<dt><i>g</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing unsigned 8-bit integers (0-255) representing the degree of green in the color.</dd> 
<dt><i>b</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing unsigned 8-bit integers (0-255) representing the degree of blue in the color.</dd> 
<dt><i>alpha</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing values (0.0-1.0) representing the alpha transparency of the color.</dd> 
<dt><i>ncol0</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of items in the <i>r</i>, <i>g</i>, <i>b</i>, and <i>alpha</i> vectors.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
