---
title: "plscmap0n(3)"
name: "plscmap0n"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscmap0n/"
description: "plscmap0n – Set number of colors in cmap0"
---

<p><b>plscmap0n</b> - Set number of colors in cmap0</p> <h2>SYNOPSIS</h2>
<pre><code>plscmap0n(ncol0)</code></pre><h2>DESCRIPTION</h2>
<p>Set number of colors in cmap0 (see the PLplot documentation). Allocate (or reallocate) cmap0, and fill with default values for those colors not previously allocated. The first 16 default colors are given in the <b>plcol0</b>(3plplot) documentation. For larger indices the default color is red.</p>
<p>The drivers are not guaranteed to support more than 16 colors.</p>
<p>Redacted form: <b>plscmap0n(ncol0)</b></p>
<p>This function is used in examples 15, 16, and 24.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ncol0</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of colors that will be allocated in the cmap0 palette. If this number is zero or less, then the value from the previous call to <b>plscmap0n</b>(3plplot) is used and if there is no previous call, then a default value is used.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
