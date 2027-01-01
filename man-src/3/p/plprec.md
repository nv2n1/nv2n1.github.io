---
title: "plprec(3)"
name: "plprec"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plprec/"
description: "plprec – Set precision in numeric labels"
---

<p><b>plprec</b> - Set precision in numeric labels</p> <h2>SYNOPSIS</h2>
<pre><code>plprec(setp, prec)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the number of places after the decimal point in numeric labels.</p>
<p>Redacted form: <b>plprec(setp, prec)</b></p>
<p>This function is used in example 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>setp</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>If <i>setp</i> is equal to 0 then PLplot automatically determines the number of places to use after the decimal point in numeric labels (like those used to label axes). If <i>setp</i> is 1 then <i>prec</i> sets the number of places.</dd> 
<dt><i>prec</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The number of characters to draw after the decimal point in numeric labels.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
