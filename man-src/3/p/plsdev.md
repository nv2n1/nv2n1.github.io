---
title: "plsdev(3)"
name: "plsdev"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsdev/"
description: "plsdev – Set the device (keyword) name"
---

<p><b>plsdev</b> - Set the device (keyword) name</p> <h2>SYNOPSIS</h2>
<pre><code>plsdev(devname)</code></pre><h2>DESCRIPTION</h2>
<p>Set the device (keyword) name.</p>
<p>Redacted form: <b>plsdev(devname)</b></p>
<p>This function is used in examples 1, 14, and 20.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>devname</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string containing the device name keyword of the required output device. If <i>devname</i> is NULL or if the first character of the string is a ``?'', the normal (prompted) start up is used.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
