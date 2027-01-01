---
title: "plsfnam(3)"
name: "plsfnam"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsfnam/"
description: "plsfnam – Set output file name"
---

<p><b>plsfnam</b> - Set output file name</p> <h2>SYNOPSIS</h2>
<pre><code>plsfnam(fnam)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the current output file name, if applicable. If the file name has not been specified and is required by the driver, the user will be prompted for it. If using the X-windows output driver, this sets the display name. This routine, if used, must be called before initializing PLplot.</p>
<p>Redacted form: <b>plsfnam(fnam)</b></p>
<p>This function is used in examples 1 and 20.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>fnam</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string containing the file name.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
