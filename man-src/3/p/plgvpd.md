---
title: "plgvpd(3)"
name: "plgvpd"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgvpd/"
description: "plgvpd – Get viewport limits in normalized device coordinates"
---

<p><b>plgvpd</b> - Get viewport limits in normalized device coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>plgvpd(p_xmin, p_xmax, p_ymin, p_ymax)</code></pre><h2>DESCRIPTION</h2>
<p>Get viewport limits in normalized device coordinates.</p>
<p>Redacted form: General: <b>plgvpd(p_xmin, p_xmax, p_ymin, p_ymax)</b></p>

<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_xmin</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the lower viewport limit of the normalized device coordinate in x.</dd> 
<dt><i>p_xmax</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the upper viewport limit of the normalized device coordinate in x.</dd> 
<dt><i>p_ymin</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the lower viewport limit of the normalized device coordinate in y.</dd> 
<dt><i>p_ymax</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the upper viewport limit of the normalized device coordinate in y.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
