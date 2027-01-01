---
title: "plgyax(3)"
name: "plgyax"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgyax/"
description: "plgyax – Get y axis parameters"
---

<p><b>plgyax</b> - Get y axis parameters</p> <h2>SYNOPSIS</h2>
<pre><code>plgyax(p_digmax, p_digits)</code></pre><h2>DESCRIPTION</h2>
<p>Identical to <b>plgxax</b>(3plplot), except that arguments are flags for y axis. See the description of <b>plgxax</b>(3plplot) for more detail.</p>
<p>Redacted form: <b>plgyax(p_digmax, p_digits)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_digmax</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the maximum number of digits for the y axis. If nonzero, the printed label has been switched to a floating-point representation when the number of digits exceeds this value.</dd> 
<dt><i>p_digits</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the actual number of digits for the numeric labels (y axis) from the last plot.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
