---
title: "plscmap1n(3)"
name: "plscmap1n"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscmap1n/"
description: "plscmap1n – Set number of colors in cmap1"
---

<p><b>plscmap1n</b> - Set number of colors in cmap1</p> <h2>SYNOPSIS</h2>
<pre><code>plscmap1n(ncol1)</code></pre><h2>DESCRIPTION</h2>
<p>Set number of colors in cmap1, (re-)allocate cmap1, and set default values if this is the first allocation (see the PLplot documentation).</p>
<p>Redacted form: <b>plscmap1n(ncol1)</b></p>
<p>This function is used in examples 8, 11, 20, and 21.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ncol1</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of colors that will be allocated in the cmap1 palette. If this number is zero or less, then the value from the previous call to <b>plscmap1n</b>(3plplot) is used and if there is no previous call, then a default value is used.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
