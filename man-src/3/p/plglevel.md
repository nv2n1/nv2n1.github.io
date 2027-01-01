---
title: "plglevel(3)"
name: "plglevel"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plglevel/"
description: "plglevel – Get the (current) run level"
---

<p><b>plglevel</b> - Get the (current) run level</p> <h2>SYNOPSIS</h2>
<pre><code>plglevel(p_level)</code></pre><h2>DESCRIPTION</h2>
<p>Get the (current) run level. Valid settings are: 0, uninitialized 1, initialized 2, viewport defined 3, world coordinates defined</p>

<p>Redacted form: <b>plglevel(p_level)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_level</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the run level.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
