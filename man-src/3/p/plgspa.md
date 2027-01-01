---
title: "plgspa(3)"
name: "plgspa"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgspa/"
description: "plgspa – Get current subpage parameters"
---

<p><b>plgspa</b> - Get current subpage parameters</p> <h2>SYNOPSIS</h2>
<pre><code>plgspa(xmin, xmax, ymin, ymax)</code></pre><h2>DESCRIPTION</h2>
<p>Gets the size of the current subpage in millimeters measured from the bottom left hand corner of the output device page or screen. Can be used in conjunction with <b>plsvpa</b>(3plplot) for setting the size of a viewport in absolute coordinates (millimeters).</p>
<p>Redacted form: <b>plgspa(xmin, xmax, ymin, ymax)</b></p>
<p>This function is used in example 23.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xmin</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the position of the left hand edge of the subpage in millimeters.</dd> 
<dt><i>xmax</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the position of the right hand edge of the subpage in millimeters.</dd> 
<dt><i>ymin</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the position of the bottom edge of the subpage in millimeters.</dd> 
<dt><i>ymax</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the position of the top edge of the subpage in millimeters.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
