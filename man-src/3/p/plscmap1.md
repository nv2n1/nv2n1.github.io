---
title: "plscmap1(3)"
name: "plscmap1"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscmap1/"
description: "plscmap1 – Set opaque RGB cmap1 colors values"
---

<p><b>plscmap1</b> - Set opaque RGB cmap1 colors values</p> <h2>SYNOPSIS</h2>
<pre><code>plscmap1(r, g, b, ncol1)</code></pre><h2>DESCRIPTION</h2>
<p>Set opaque cmap1 colors (see the PLplot documentation) using RGB vector values. This function also sets the number of cmap1 colors. N.B. Continuous cmap1 colors are indexed with a floating-point index in the range from 0.0-1.0 which is linearly transformed (e.g., by <b>plcol1</b>(3plplot)) to an integer index of these RGB vectors in the range from 0 to <i>ncol1-1</i>. So in order for this continuous color model to work properly, it is the responsibility of the user of <b>plscmap1</b>(3plplot) to insure that these RGB vectors are continuous functions of their integer indices.</p>
<p>Redacted form: <b>plscmap1(r, g, b)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>r</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector that represents (using unsigned 8-bit integers in the range from 0-255) the degree of red in the color as a continuous function of the integer index of the vector.</dd> 
<dt><i>g</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector that represents (using unsigned 8-bit integers in the range from 0-255) the degree of green in the color as a continuous function of the integer index of the vector.</dd> 
<dt><i>b</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector that represents (using unsigned 8-bit integers in the range from 0-255) the degree of blue in the color as a continuous function of the integer index of the vector.</dd> 
<dt><i>ncol1</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of items in the <i>r</i>, <i>g</i>, and <i>b</i> vectors.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
