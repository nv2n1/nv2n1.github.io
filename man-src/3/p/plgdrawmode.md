---
title: "plgdrawmode(3)"
name: "plgdrawmode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgdrawmode/"
description: "plgdrawmode – Get drawing mode (depends on device support!)"
---

<p><b>plgdrawmode</b> - Get drawing mode (depends on device support!)</p> <h2>SYNOPSIS</h2>
<pre><code>plgdrawmode()</code></pre><h2>DESCRIPTION</h2>
<p>Get drawing mode. Note only one device driver (cairo) currently supports this at the moment, and for that case the PLINT value returned by this function is one of PL_DRAWMODE_DEFAULT, PL_DRAWMODE_REPLACE, PL_DRAWMODE_XOR, or PL_DRAWMODE_UNKNOWN. This function returns PL_DRAWMODE_UNKNOWN for the rest of the device drivers. See also <b>plsdrawmode</b>(3plplot).</p>
<p>Redacted form: <b>plgdrawmode()</b></p>
<p>This function is used in example 34.</p> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
