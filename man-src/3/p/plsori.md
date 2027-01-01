---
title: "plsori(3)"
name: "plsori"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsori/"
description: "plsori – Set orientation"
---

<p><b>plsori</b> - Set orientation</p> <h2>SYNOPSIS</h2>
<pre><code>plsori(ori)</code></pre><h2>DESCRIPTION</h2>
<p>Set integer plot orientation parameter. This function is identical to <b>plsdiori</b>(3plplot) except for the type of the argument, and should be used in the same way. See the documentation of <b>plsdiori</b>(3plplot) for details.</p>
<p>Redacted form: <b>plsori(ori)</b></p>
<p>This function is used in example 3.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ori</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Orientation value (0 for landscape, 1 for portrait, etc.) The value is multiplied by 90 degrees to get the angle.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
