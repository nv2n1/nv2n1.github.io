---
title: "plschr(3)"
name: "plschr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plschr/"
description: "plschr – Set character size"
---

<p><b>plschr</b> - Set character size</p> <h2>SYNOPSIS</h2>
<pre><code>plschr(def, scale)</code></pre><h2>DESCRIPTION</h2>
<p>This sets up the size of all subsequent characters drawn. The actual height of a character is the product of the default character size and a scaling factor.</p>
<p>Redacted form: <b>plschr(def, scale)</b></p>
<p>This function is used in examples 2, 13, 23, and 24.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>def</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The default height of a character in millimeters, should be set to zero if the default height is to remain unchanged. For rasterized drivers the dx and dy values specified in <b>plspage</b>(3plplot) are used to convert from mm to pixels (note the different unit systems used). This dpi aware scaling is not implemented for all drivers yet.</dd> 
<dt><i>scale</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Scale factor to be applied to default to get actual character height.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
