---
title: "plsdiori(3)"
name: "plsdiori"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsdiori/"
description: "plsdiori – Set plot orientation"
---

<p><b>plsdiori</b> - Set plot orientation</p> <h2>SYNOPSIS</h2>
<pre><code>plsdiori(rot)</code></pre><h2>DESCRIPTION</h2>
<p>Set plot orientation parameter which is multiplied by 90 degrees to obtain the angle of rotation. Note, arbitrary rotation parameters such as 0.2 (corresponding to 18 degrees) are possible, but the usual values for the rotation parameter are 0., 1., 2., and 3. corresponding to 0 degrees (landscape mode), 90 degrees (portrait mode), 180 degrees (seascape mode), and 270 degrees (upside-down mode). If <b>plsdiori</b>(3plplot) is not called the default value of <i>rot</i> is 0.</p>
<p>N.B. aspect ratio is unaffected by calls to <b>plsdiori</b>(3plplot). So you will probably want to change the aspect ratio to a value suitable for the plot orientation using a call to <b>plsdidev</b>(3plplot) or the command-line options <i>-a</i> or <i>-freeaspect</i>. For more documentation of those options see the PLplot documentation. Such command-line options can be set internally using <b>plsetopt</b>(3plplot) or set directly using the command line and parsed using a call to <b>plparseopts</b>(3plplot).</p>
<p>Redacted form: <b>plsdiori(rot)</b></p>
<p>This function is not used in any examples.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>rot</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Plot orientation parameter.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
