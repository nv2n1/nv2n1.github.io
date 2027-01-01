---
title: "plstar(3)"
name: "plstar"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plstar/"
description: "plstar – Initialization"
---

<p><b>plstar</b> - Initialization</p> <h2>SYNOPSIS</h2>
<pre><code>plstar(nx, ny)</code></pre><h2>DESCRIPTION</h2>
<p>Initializing the plotting package. The program prompts for the device keyword or number of the desired output device. Hitting a RETURN in response to the prompt is the same as selecting the first device. If only one device is enabled when PLplot is installed, <b>plstar</b>(3plplot) will issue no prompt. The output device is divided into <i>nx</i> by <i>ny</i> subpages, each of which may be used independently. The subroutine <b>pladv</b>(3plplot) is used to advance from one subpage to the next.</p>
<p>Redacted form: <b>plstar(nx, ny)</b></p>
<p>This function is used in example 1.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>nx</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of subpages to divide output page in the x direction.</dd> 
<dt><i>ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of subpages to divide output page in the y direction.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
