---
title: "plhlsrgb(3)"
name: "plhlsrgb"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plhlsrgb/"
description: "plhlsrgb – Convert HLS color to RGB"
---

<p><b>plhlsrgb</b> - Convert HLS color to RGB</p> <h2>SYNOPSIS</h2>
<pre><code>plhlsrgb(h, l, s, p_r, p_g, p_b)</code></pre><h2>DESCRIPTION</h2>
<p>Convert HLS color coordinates to RGB.</p>
<p>Redacted form: General: <b>plhlsrgb(h, l, s, p_r, p_g, p_b)</b></p>

<p>This function is used in example 2.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>h</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Hue in degrees (0.0-360.0) on the color cylinder.</dd> 
<dt><i>l</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Lightness expressed as a fraction (0.0-1.0) of the axis of the color cylinder.</dd> 
<dt><i>s</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Saturation expressed as a fraction (0.0-1.0) of the radius of the color cylinder.</dd> 
<dt><i>p_r</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the red intensity (0.0-1.0) of the color.</dd> 
<dt><i>p_g</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the green intensity (0.0-1.0) of the color.</dd> 
<dt><i>p_b</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the blue intensity (0.0-1.0) of the color.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
