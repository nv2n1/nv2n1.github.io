---
title: "plgdidev(3)"
name: "plgdidev"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgdidev/"
description: "plgdidev – Get parameters that define current device-space window"
---

<p><b>plgdidev</b> - Get parameters that define current device-space window</p> <h2>SYNOPSIS</h2>
<pre><code>plgdidev(p_mar, p_aspect, p_jx, p_jy)</code></pre><h2>DESCRIPTION</h2>
<p>Get relative margin width, aspect ratio, and relative justification that define current device-space window. If <b>plsdidev</b>(3plplot) has not been called the default values pointed to by <i>p_mar</i>, <i>p_aspect</i>, <i>p_jx</i>, and <i>p_jy</i> will all be 0.</p>
<p>Redacted form: <b>plgdidev(p_mar, p_aspect, p_jx, p_jy)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_mar</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the relative margin width.</dd> 
<dt><i>p_aspect</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the aspect ratio.</dd> 
<dt><i>p_jx</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the relative justification in x.</dd> 
<dt><i>p_jy</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the relative justification in y.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
