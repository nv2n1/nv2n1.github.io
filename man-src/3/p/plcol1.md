---
title: "plcol1(3)"
name: "plcol1"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plcol1/"
description: "plcol1 – Set color, cmap1"
---

<p><b>plcol1</b> - Set color, cmap1</p> <h2>SYNOPSIS</h2>
<pre><code>plcol1(col1)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the color for cmap1 (see the PLplot documentation).</p>
<p>Redacted form: <b>plcol1(col1)</b></p>
<p>This function is used in examples 12 and 21.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>col1</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>This value must be in the range (0.0-1.0) and is mapped to color using the continuous cmap1 palette which by default ranges from blue to the background color to red. The cmap1 palette can also be straightforwardly changed by the user with <b>plscmap1</b>(3plplot) or <b>plscmap1l</b>(3plplot).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
