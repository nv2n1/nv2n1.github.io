---
title: "plscolbga(3)"
name: "plscolbga"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscolbga/"
description: "plscolbga – Set the background color by 8-bit RGB value and PLFLT alpha transparency value."
---

<p><b>plscolbga</b> - Set the background color by 8-bit RGB value and PLFLT alpha transparency value.</p> <h2>SYNOPSIS</h2>
<pre><code>plscolbga(r, g, b, alpha)</code></pre><h2>DESCRIPTION</h2>
<p>Set the background color (color 0 in cmap0) by 8-bit RGB value and PLFLT alpha transparency value (see the PLplot documentation).</p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>r</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Unsigned 8-bit integer (0-255) representing the degree of red in the color.</dd> 
<dt><i>g</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Unsigned 8-bit integer (0-255) representing the degree of green in the color.</dd> 
<dt><i>b</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Unsigned 8-bit integer (0-255) representing the degree of blue in the color.</dd> 
<dt><i>alpha</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Value of the alpha transparency in the range (0.0-1.0).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
