---
title: "plinit(3)"
name: "plinit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plinit/"
description: "plinit – Initialize PLplot"
---

<p><b>plinit</b> - Initialize PLplot</p> <h2>SYNOPSIS</h2>
<pre><code>plinit()</code></pre><h2>DESCRIPTION</h2>
<p>Initializing the plotting package. The program prompts for the device keyword or number of the desired output device. Hitting a RETURN in response to the prompt is the same as selecting the first device. <b>plinit</b>(3plplot) will issue no prompt if either the device was specified previously (via command line flag, the <b>plsetopt</b>(3plplot) function, or the <b>plsdev</b>(3plplot) function), or if only one device is enabled when PLplot is installed. If subpages have been specified, the output device is divided into nx by ny subpages, each of which may be used independently. If <b>plinit</b>(3plplot) is called again during a program, the previously opened file will be closed. The subroutine <b>pladv</b>(3plplot) is used to advance from one subpage to the next.</p>
<p>Redacted form: <b>plinit()</b></p>
<p>This function is used in all of the examples.</p> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
