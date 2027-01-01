---
title: "plscolbg(3)"
name: "plscolbg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscolbg/"
description: "plscolbg – Set the background color by 8-bit RGB value"
---

<p><b>plscolbg</b> - Set the background color by 8-bit RGB value</p> <h2>SYNOPSIS</h2>
<pre><code>plscolbg(r, g, b)</code></pre><h2>DESCRIPTION</h2>
<p>Set the background color (color 0 in cmap0) by 8-bit RGB value (see the PLplot documentation).</p>
<p>Redacted form: <b>plscolbg(r, g, b)</b></p>
<p>This function is used in examples 15 and 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>r</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Unsigned 8-bit integer (0-255) representing the degree of red in the color.</dd> 
<dt><i>g</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Unsigned 8-bit integer (0-255) representing the degree of green in the color.</dd> 
<dt><i>b</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Unsigned 8-bit integer (0-255) representing the degree of blue in the color.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
