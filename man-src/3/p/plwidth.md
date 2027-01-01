---
title: "plwidth(3)"
name: "plwidth"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plwidth/"
description: "plwidth – Set pen width"
---

<p><b>plwidth</b> - Set pen width</p> <h2>SYNOPSIS</h2>
<pre><code>plwidth(width)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the pen width.</p>
<p>Redacted form: <b>plwidth(width)</b></p>
<p>This function is used in examples 1 and 2.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>width</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The desired pen width. If <i>width</i> is negative or the same as the previous value no action is taken. <i>width</i> = 0. should be interpreted as as the minimum valid pen width for the device. The interpretation of positive <i>width</i> values is also device dependent.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
