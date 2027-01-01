---
title: "plgcol0a(3)"
name: "plgcol0a"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgcol0a/"
description: "plgcol0a – Returns 8-bit RGB values and PLFLT alpha transparency value for given color index from cmap0"
---

<p><b>plgcol0a</b> - Returns 8-bit RGB values and PLFLT alpha transparency value for given color index from cmap0</p> <h2>SYNOPSIS</h2>
<pre><code>plgcol0a(icol0, r, g, b, alpha)</code></pre><h2>DESCRIPTION</h2>
<p>Returns 8-bit RGB values (0-255) and PLFLT alpha transparency value (0.0-1.0) for given color from cmap0 (see the PLplot documentation). Values are negative if an invalid color id is given.</p>
<p>Redacted form: <b>plgcola(r, g, b)</b></p>
<p>This function is used in example 30.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>icol0</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Index of desired cmap0 color.</dd> 
<dt><i>r</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the red intensity in the range from 0 to 255.</dd> 
<dt><i>g</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the green intensity in the range from 0 to 255.</dd> 
<dt><i>b</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the blue intensity in the range from 0 to 255.</dd> 
<dt><i>alpha</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the alpha transparency in the range from (0.0-1.0).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
