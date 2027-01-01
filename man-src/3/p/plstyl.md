---
title: "plstyl(3)"
name: "plstyl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plstyl/"
description: "plstyl – Set line style"
---

<p><b>plstyl</b> - Set line style</p> <h2>SYNOPSIS</h2>
<pre><code>plstyl(nms, mark, space)</code></pre><h2>DESCRIPTION</h2>
<p>This sets up the line style for all lines subsequently drawn. A line consists of segments in which the pen is alternately down and up. The lengths of these segments are passed in the vectors <i>mark</i> and <i>space</i> respectively. The number of mark-space pairs is specified by <i>nms</i>. In order to return the line style to the default continuous line, <b>plstyl</b>(3plplot) should be called with <i>nms</i> =0 .(see also <b>pllsty</b>(3plplot))</p>
<p>Redacted form: <b>plstyl(mark, space)</b></p>
<p>This function is used in examples 1, 9, and 14.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>nms</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The number of <i>mark</i> and <i>space</i> elements in a line. Thus a simple broken line can be obtained by setting <i>nms</i>=1 . A continuous line is specified by setting <i>nms</i>=0 .</dd> 
<dt><i>mark</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the lengths of the segments during which the pen is down, measured in micrometers.</dd> 
<dt><i>space</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the lengths of the segments during which the pen is up, measured in micrometers.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
