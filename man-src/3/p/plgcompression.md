---
title: "plgcompression(3)"
name: "plgcompression"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgcompression/"
description: "plgcompression – Get the current device-compression setting"
---

<p><b>plgcompression</b> - Get the current device-compression setting</p> <h2>SYNOPSIS</h2>
<pre><code>plgcompression(compression)</code></pre><h2>DESCRIPTION</h2>
<p>Get the current device-compression setting. This parameter is only used for drivers that provide compression.</p>
<p>Redacted form: <b>plgcompression(compression)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>compression</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the compression setting for the current device.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
