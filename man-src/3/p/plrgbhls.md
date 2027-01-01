---
title: "plrgbhls(3)"
name: "plrgbhls"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plrgbhls/"
description: "plrgbhls – Convert RGB color to HLS"
---

<p><b>plrgbhls</b> - Convert RGB color to HLS</p> <h2>SYNOPSIS</h2>
<pre><code>plrgbhls(r, g, b, p_h, p_l, p_s)</code></pre><h2>DESCRIPTION</h2>
<p>Convert RGB color coordinates to HLS</p>
<p>Redacted form: General: <b>plrgbhls(r, g, b, p_h, p_l, p_s)</b></p>

<p>This function is used in example 2.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>r</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Red intensity (0.0-1.0) of the color.</dd> 
<dt><i>g</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Green intensity (0.0-1.0) of the color.</dd> 
<dt><i>b</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Blue intensity (0.0-1.0) of the color.</dd> 
<dt><i>p_h</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the hue in degrees (0.0-360.0) on the color cylinder.</dd> 
<dt><i>p_l</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the lightness expressed as a fraction (0.0-1.0) of the axis of the color cylinder.</dd> 
<dt><i>p_s</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the saturation expressed as a fraction (0.0-1.0) of the radius of the color cylinder.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
