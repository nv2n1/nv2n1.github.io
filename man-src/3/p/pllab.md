---
title: "pllab(3)"
name: "pllab"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pllab/"
description: "pllab – Simple routine to write labels"
---

<p><b>pllab</b> - Simple routine to write labels</p> <h2>SYNOPSIS</h2>
<pre><code>pllab(xlabel, ylabel, tlabel)</code></pre><h2>DESCRIPTION</h2>
<p>Routine for writing simple labels. Use <b>plmtex</b>(3plplot) for more complex labels.</p>
<p>Redacted form: <b>pllab(xlabel, ylabel, tlabel)</b></p>
<p>This function is used in examples 1, 5, 9, 12, 14-16, 20-22, and 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xlabel</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string specifying the label for the x axis.</dd> 
<dt><i>ylabel</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string specifying the label for the y axis.</dd> 
<dt><i>tlabel</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string specifying the title of the plot.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
