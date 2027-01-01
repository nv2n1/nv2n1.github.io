---
title: "plgra(3)"
name: "plgra"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgra/"
description: "plgra – Switch to graphics screen"
---

<p><b>plgra</b> - Switch to graphics screen</p> <h2>SYNOPSIS</h2>
<pre><code>plgra()</code></pre><h2>DESCRIPTION</h2>
<p>Sets an interactive device to graphics mode, used in conjunction with <b>pltext</b>(3plplot) to allow graphics and text to be interspersed. On a device which supports separate text and graphics windows, this command causes control to be switched to the graphics window. If already in graphics mode, this command is ignored. It is also ignored on devices which only support a single window or use a different method for shifting focus. See also <b>pltext</b>(3plplot).</p>
<p>Redacted form: <b>plgra()</b></p>
<p>This function is used in example 1.</p> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
