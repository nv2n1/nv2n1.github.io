---
title: "plpat(3)"
name: "plpat"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plpat/"
description: "plpat – Set area line fill pattern"
---

<p><b>plpat</b> - Set area line fill pattern</p> <h2>SYNOPSIS</h2>
<pre><code>plpat(nlin, inc, del)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the area line fill pattern to be used, e.g., for calls to <b>plfill</b>(3plplot). The pattern consists of 1 or 2 sets of parallel lines with specified inclinations and spacings. The arguments to this routine are the number of sets to use (1 or 2) followed by two vectors (with 1 or 2 elements) specifying the inclinations in tenths of a degree and the spacing in micrometers. (See also <b>plpsty</b>(3plplot))</p>
<p>Redacted form: General: <b>plpat(inc, del)</b></p>

<p>This function is used in example 15.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>nlin</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of sets of lines making up the pattern, either 1 or 2.</dd> 
<dt><i>inc</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlin</i> values of the inclination in tenths of a degree. (Should be between -900 and 900).</dd> 
<dt><i>del</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlin</i> values of the spacing in micrometers between the lines making up the pattern.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
