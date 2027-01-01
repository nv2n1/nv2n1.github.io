---
title: "plgdev(3)"
name: "plgdev"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgdev/"
description: "plgdev – Get the current device (keyword) name"
---

<p><b>plgdev</b> - Get the current device (keyword) name</p> <h2>SYNOPSIS</h2>
<pre><code>plgdev(p_dev)</code></pre><h2>DESCRIPTION</h2>
<p>Get the current device (keyword) name. Note: you must have allocated space for this (80 characters is safe).</p>
<p>Redacted form: <b>plgdev(p_dev)</b></p>
<p>This function is used in example 14.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_dev</i> (<b>PLCHAR_NC_VECTOR</b>(3plplot), output)</dt> 
<dd>Returned ascii character string (with preallocated length of 80 characters or more) containing the device (keyword) name.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
