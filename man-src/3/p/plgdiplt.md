---
title: "plgdiplt(3)"
name: "plgdiplt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgdiplt/"
description: "plgdiplt – Get parameters that define current plot-space window"
---

<p><b>plgdiplt</b> - Get parameters that define current plot-space window</p> <h2>SYNOPSIS</h2>
<pre><code>plgdiplt(p_xmin, p_ymin, p_xmax, p_ymax)</code></pre><h2>DESCRIPTION</h2>
<p>Get relative minima and maxima that define current plot-space window. If <b>plsdiplt</b>(3plplot) has not been called the default values pointed to by <i>p_xmin</i>, <i>p_ymin</i>, <i>p_xmax</i>, and <i>p_ymax</i> will be 0., 0., 1., and 1.</p>
<p>Redacted form: <b>plgdiplt(p_xmin, p_ymin, p_xmax, p_ymax)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_xmin</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the relative minimum in x.</dd> 
<dt><i>p_ymin</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the relative minimum in y.</dd> 
<dt><i>p_xmax</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the relative maximum in x.</dd> 
<dt><i>p_ymax</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the relative maximum in y.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
