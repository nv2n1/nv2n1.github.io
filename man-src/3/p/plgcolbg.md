---
title: "plgcolbg(3)"
name: "plgcolbg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgcolbg/"
description: "plgcolbg – Returns the background color (cmap0[0]) by 8-bit RGB value"
---

<p><b>plgcolbg</b> - Returns the background color (cmap0[0]) by 8-bit RGB value</p> <h2>SYNOPSIS</h2>
<pre><code>plgcolbg(r, g, b)</code></pre><h2>DESCRIPTION</h2>
<p>Returns the background color (cmap0[0]) by 8-bit RGB value.</p>
<p>Redacted form: <b>plgcolbg(r, g, b)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>r</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the red intensity in the range from 0 to 255.</dd> 
<dt><i>g</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the green intensity in the range from 0 to 255.</dd> 
<dt><i>b</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the blue intensity in the range from 0 to 255.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
