---
title: "plsdrawmode(3)"
name: "plsdrawmode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsdrawmode/"
description: "plsdrawmode – Set drawing mode (depends on device support!)"
---

<p><b>plsdrawmode</b> - Set drawing mode (depends on device support!)</p> <h2>SYNOPSIS</h2>
<pre><code>plsdrawmode(mode)</code></pre><h2>DESCRIPTION</h2>
<p>Set drawing mode. Note only one device driver (cairo) currently supports this at the moment. See also <b>plgdrawmode</b>(3plplot).</p>
<p>Redacted form: <b>plsdrawmode(mode)</b></p>
<p>This function is used in example 34.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mode</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Control variable which species the drawing mode (one of PL_DRAWMODE_DEFAULT, PL_DRAWMODE_REPLACE, or PL_DRAWMODE_XOR) to use.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
