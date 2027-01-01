---
title: "plgpage(3)"
name: "plgpage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgpage/"
description: "plgpage – Get page parameters"
---

<p><b>plgpage</b> - Get page parameters</p> <h2>SYNOPSIS</h2>
<pre><code>plgpage(p_xp, p_yp, p_xleng, p_yleng, p_xoff, p_yoff)</code></pre><h2>DESCRIPTION</h2>
<p>Gets the current page configuration. The length and offset values are expressed in units that are specific to the current driver. For instance: screen drivers will usually interpret them as number of pixels, whereas printer drivers will usually use mm.</p>
<p>Redacted form: <b>plgpage(p_xp, p_yp, p_xleng, p_yleng, p_xoff, p_yoff)</b></p>
<p>This function is used in examples 14 and 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_xp</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the number of pixels/inch (DPI) in x.</dd> 
<dt><i>p_yp</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the number of pixels/inch (DPI) in y.</dd> 
<dt><i>p_xleng</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the x page length.</dd> 
<dt><i>p_yleng</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the y page length.</dd> 
<dt><i>p_xoff</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the x page offset.</dd> 
<dt><i>p_yoff</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the y page offset.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
