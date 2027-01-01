---
title: "plscmap1a(3)"
name: "plscmap1a"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscmap1a/"
description: "plscmap1a – Set semitransparent cmap1 RGBA colors."
---

<p><b>plscmap1a</b> - Set semitransparent cmap1 RGBA colors.</p> <h2>SYNOPSIS</h2>
<pre><code>plscmap1a(r, g, b, alpha, ncol1)</code></pre><h2>DESCRIPTION</h2>
<p>Set semitransparent cmap1 colors (see the PLplot documentation) using RGBA vector values. This function also sets the number of cmap1 colors. N.B. Continuous cmap1 colors are indexed with a floating-point index in the range from 0.0-1.0 which is linearly transformed (e.g., by <b>plcol1</b>(3plplot)) to an integer index of these RGBA vectors in the range from 0 to <i>ncol1-1</i>. So in order for this continuous color model to work properly, it is the responsibility of the user of <b>plscmap1</b>(3plplot) to insure that these RGBA vectors are continuous functions of their integer indices.</p>
<p>Redacted form: <b>plscmap1a(r, g, b, alpha)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>r</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector that represents (using unsigned 8-bit integers in the range from 0-255) the degree of red in the color as a continuous function of the integer index of the vector.</dd> 
<dt><i>g</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector that represents (using unsigned 8-bit integers in the range from 0-255) the degree of green in the color as a continuous function of the integer index of the vector.</dd> 
<dt><i>b</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector that represents (using unsigned 8-bit integers in the range from 0-255) the degree of blue in the color as a continuous function of the integer index of the vector.</dd> 
<dt><i>alpha</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector that represents (using PLFLT values in the range from 0.0-1.0 where 0.0 corresponds to completely transparent and 1.0 corresponds to completely opaque) the alpha transparency of the color as a continuous function of the integer index of the vector.</dd> 
<dt><i>ncol1</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of items in the <i>r</i>, <i>g</i>, <i>b</i>, and <i>alpha</i> vectors.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
