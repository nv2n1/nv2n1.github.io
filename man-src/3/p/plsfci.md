---
title: "plsfci(3)"
name: "plsfci"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsfci/"
description: "plsfci – Set FCI (font characterization integer)"
---

<p><b>plsfci</b> - Set FCI (font characterization integer)</p> <h2>SYNOPSIS</h2>
<pre><code>plsfci(fci)</code></pre><h2>DESCRIPTION</h2>
<p>Sets font characteristics to be used at the start of the next string using the FCI approach. See the PLplot documentation for more information. Note, <b>plsfont</b>(3plplot) (which calls <b>plsfci</b>(3plplot) internally) provides a more user-friendly API for setting the font characterisitics.</p>
<p>Redacted form: General: <b>plsfci(fci)</b></p>

<p>This function is used in example 23.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>fci</i> (<b>PLUNICODE</b>(3plplot), input)</dt> 
<dd>PLUNICODE (unsigned 32-bit integer) value of FCI.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
