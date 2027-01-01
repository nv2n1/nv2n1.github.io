---
title: "plsstrm(3)"
name: "plsstrm"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsstrm/"
description: "plsstrm – Set current output stream"
---

<p><b>plsstrm</b> - Set current output stream</p> <h2>SYNOPSIS</h2>
<pre><code>plsstrm(strm)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the number of the current output stream. The stream number defaults to 0 unless changed by this routine. The first use of this routine must be followed by a call initializing PLplot (e.g. <b>plstar</b>(3plplot)).</p>
<p>Redacted form: <b>plsstrm(strm)</b></p>
<p>This function is examples 1,14,20.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>strm</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The current stream number.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
