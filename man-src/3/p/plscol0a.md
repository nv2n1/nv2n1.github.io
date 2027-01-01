---
title: "plscol0a(3)"
name: "plscol0a"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscol0a/"
description: "plscol0a – Set 8-bit RGB values and PLFLT alpha transparency value for given cmap0 color index"
---

<p><b>plscol0a</b> - Set 8-bit RGB values and PLFLT alpha transparency value for given cmap0 color index</p> <h2>SYNOPSIS</h2>
<pre><code>plscol0a(icol0, r, g, b, alpha)</code></pre><h2>DESCRIPTION</h2>
<p>Set 8-bit RGB value and PLFLT alpha transparency value for given cmap0 (see the PLplot documentation) index. Overwrites the previous color value for the given index and, thus, does not result in any additional allocation of space for colors.</p>
<p>This function is used in example 30.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>icol0</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Color index. Must be less than the maximum number of colors (which is set by default, by <b>plscmap0n</b>(3plplot), or even by <b>plscmap0</b>(3plplot)).</dd> 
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
