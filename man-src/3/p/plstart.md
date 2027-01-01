---
title: "plstart(3)"
name: "plstart"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plstart/"
description: "plstart – Initialization"
---

<p><b>plstart</b> - Initialization</p> <h2>SYNOPSIS</h2>
<pre><code>plstart(devname, nx, ny)</code></pre><h2>DESCRIPTION</h2>
<p>Alternative to <b>plstar</b>(3plplot) for initializing the plotting package. The device name keyword for the desired output device must be supplied as an argument. These keywords are the same as those printed out by <b>plstar</b>(3plplot). If the requested device is not available, or if the input string is empty or begins with ``?'', the prompted start up of <b>plstar</b>(3plplot) is used. This routine also divides the output device page into <i>nx</i> by <i>ny</i> subpages, each of which may be used independently. The subroutine <b>pladv</b>(3plplot) is used to advance from one subpage to the next.</p>
<p>Redacted form: General: <b>plstart(devname, nx, ny)</b></p>

<p>This function is not used in any examples.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>devname</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string containing the device name keyword of the required output device. If <i>devname</i> is NULL or if the first character of the string is a ``?'', the normal (prompted) start up is used.</dd> 
<dt><i>nx</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of subpages to divide output page in the x direction.</dd> 
<dt><i>ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of subpages to divide output page in the y direction.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
