---
title: "plgxax(3)"
name: "plgxax"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgxax/"
description: "plgxax – Get x axis parameters"
---

<p><b>plgxax</b> - Get x axis parameters</p> <h2>SYNOPSIS</h2>
<pre><code>plgxax(p_digmax, p_digits)</code></pre><h2>DESCRIPTION</h2>
<p>Returns current values of the <i>p_digmax</i> and <i>p_digits</i> flags for the x axis. <i>p_digits</i> is updated after the plot is drawn, so this routine should only be called after the call to <b>plbox</b>(3plplot) (or <b>plbox3</b>(3plplot)) is complete. See the PLplot documentation for more information.</p>
<p>Redacted form: <b>plgxax(p_digmax, p_digits)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_digmax</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the maximum number of digits for the x axis. If nonzero, the printed label has been switched to a floating-point representation when the number of digits exceeds this value.</dd> 
<dt><i>p_digits</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the actual number of digits for the numeric labels (x axis) from the last plot.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
