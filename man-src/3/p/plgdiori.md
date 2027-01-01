---
title: "plgdiori(3)"
name: "plgdiori"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgdiori/"
description: "plgdiori – Get plot orientation"
---

<p><b>plgdiori</b> - Get plot orientation</p> <h2>SYNOPSIS</h2>
<pre><code>plgdiori(p_rot)</code></pre><h2>DESCRIPTION</h2>
<p>Get plot orientation parameter which is multiplied by 90 degrees to obtain the angle of rotation. Note, arbitrary rotation parameters such as 0.2 (corresponding to 18 degrees) are possible, but the usual values for the rotation parameter are 0., 1., 2., and 3. corresponding to 0 degrees (landscape mode), 90 degrees (portrait mode), 180 degrees (seascape mode), and 270 degrees (upside-down mode). If <b>plsdiori</b>(3plplot) has not been called the default value pointed to by <i>p_rot</i> will be 0.</p>
<p>Redacted form: <b>plgdiori(p_rot)</b></p>
<p>This function is not used in any examples.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_rot</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the orientation parameter.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
