---
title: "plgver(3)"
name: "plgver"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgver/"
description: "plgver – Get the current library version number"
---

<p><b>plgver</b> - Get the current library version number</p> <h2>SYNOPSIS</h2>
<pre><code>plgver(p_ver)</code></pre><h2>DESCRIPTION</h2>
<p>Get the current library version number. Note: you must have allocated space for this (80 characters is safe).</p>
<p>Redacted form: <b>plgver(p_ver)</b></p>
<p>This function is used in example 1.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_ver</i> (<b>PLCHAR_NC_VECTOR</b>(3plplot), output)</dt> 
<dd>Returned ascii character string (with preallocated length of 80 characters or more) containing the PLplot version number.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
