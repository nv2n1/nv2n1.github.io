---
title: "plsxax(3)"
name: "plsxax"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsxax/"
description: "plsxax – Set x axis parameters"
---

<p><b>plsxax</b> - Set x axis parameters</p> <h2>SYNOPSIS</h2>
<pre><code>plsxax(digmax, digits)</code></pre><h2>DESCRIPTION</h2>
<p>Sets values of the <i>digmax</i> and <i>digits</i> flags for the x axis. See the PLplot documentation for more information.</p>
<p>Redacted form: <b>plsxax(digmax, digits)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>digmax</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Variable to set the maximum number of digits for the x axis. If nonzero, the printed label will be switched to a floating-point representation when the number of digits exceeds <i>digmax</i>.</dd> 
<dt><i>digits</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Field digits value. Currently, changing its value here has no effect since it is set only by <b>plbox</b>(3plplot) or <b>plbox3</b>(3plplot). However, the user may obtain its value after a call to either of these functions by calling <b>plgxax</b>(3plplot).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
