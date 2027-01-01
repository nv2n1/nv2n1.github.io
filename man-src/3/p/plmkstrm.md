---
title: "plmkstrm(3)"
name: "plmkstrm"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plmkstrm/"
description: "plmkstrm – Creates a new stream and makes it the default"
---

<p><b>plmkstrm</b> - Creates a new stream and makes it the default</p> <h2>SYNOPSIS</h2>
<pre><code>plmkstrm(p_strm)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new stream and makes it the default. Differs from using <b>plsstrm</b>(3plplot), in that a free stream number is found, and returned. Unfortunately, I have to start at stream 1 and work upward, since stream 0 is preallocated. One of the big flaws in the PLplot API is that no initial, library-opening call is required. So stream 0 must be preallocated, and there is no simple way of determining whether it is already in use or not.</p>
<p>Redacted form: <b>plmkstrm(p_strm)</b></p>
<p>This function is used in examples 1 and 20.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_strm</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the stream number of the created stream.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
