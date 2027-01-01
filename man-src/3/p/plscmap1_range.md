---
title: "plscmap1_range(3)"
name: "plscmap1_range"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscmap1_range/"
description: "plscmap1_range – Set the cmap1 argument range for continuous color plots"
---

<p><b>plscmap1_range</b> - Set the cmap1 argument range for continuous color plots</p> <h2>SYNOPSIS</h2>
<pre><code>plscmap1_range(min_color, max_color)</code></pre><h2>DESCRIPTION</h2>
<p>Set the cmap1 argument range for continuous color plots that corresponds to the range of data values. The maximum range corresponding to the entire cmap1 palette is 0.0-1.0, and the smaller the cmap1 argument range that is specified with this routine, the smaller the subset of the cmap1 color palette that is used to represent the continuous data being plotted. If <i>min_color</i> is greater than <i>max_color</i> or <i>max_color</i> is greater than 1.0 or <i>min_color</i> is less than 0.0 then no change is made to the cmap1 argument range. (Use <b>plgcmap1_range</b>(3plplot) to get the cmap1 argument range.)</p>
<p>Redacted form: <b>plscmap1_range(min_color, max_color)</b></p>
<p>This function is currently used in example 33.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>min_color</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The minimum cmap1 argument. If less than 0.0, then 0.0 is used instead.</dd> 
<dt><i>max_color</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The maximum cmap1 argument. If greater than 1.0, then 1.0 is used instead.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
