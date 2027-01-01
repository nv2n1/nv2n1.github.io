---
title: "plsyax(3)"
name: "plsyax"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsyax/"
description: "plsyax – Set y axis parameters"
---

<p><b>plsyax</b> - Set y axis parameters</p> <h2>SYNOPSIS</h2>
<pre><code>plsyax(digmax, digits)</code></pre><h2>DESCRIPTION</h2>
<p>Identical to <b>plsxax</b>(3plplot), except that arguments are flags for y axis. See the description of <b>plsxax</b>(3plplot) for more detail.</p>
<p>Redacted form: <b>plsyax(digmax, digits)</b></p>
<p>This function is used in examples 1, 14, and 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>digmax</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Variable to set the maximum number of digits for the y axis. If nonzero, the printed label will be switched to a floating-point representation when the number of digits exceeds <i>digmax</i>.</dd> 
<dt><i>digits</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Field digits value. Currently, changing its value here has no effect since it is set only by <b>plbox</b>(3plplot) or <b>plbox3</b>(3plplot). However, the user may obtain its value after a call to either of these functions by calling <b>plgyax</b>(3plplot).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
