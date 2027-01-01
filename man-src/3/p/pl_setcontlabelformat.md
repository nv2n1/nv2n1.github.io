---
title: "pl_setcontlabelformat(3)"
name: "pl_setcontlabelformat"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pl_setcontlabelformat/"
description: "pl_setcontlabelformat – Set format of numerical label for contours"
---

<p><b>pl_setcontlabelformat</b> - Set format of numerical label for contours</p> <h2>SYNOPSIS</h2>
<pre><code>pl_setcontlabelformat(lexp, sigdig)</code></pre><h2>DESCRIPTION</h2>
<p>Set format of numerical label for contours.</p>
<p>Redacted form: <b>pl_setcontlabelformat(lexp, sigdig)</b></p>
<p>This function is used example 9.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>lexp</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>If the contour numerical label is greater than 10^(lexp) or less than 10^(-lexp), then the exponential format is used. Default value of lexp is 4.</dd> 
<dt><i>sigdig</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of significant digits. Default value is 2.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
