---
title: "plscompression(3)"
name: "plscompression"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscompression/"
description: "plscompression – Set device-compression level"
---

<p><b>plscompression</b> - Set device-compression level</p> <h2>SYNOPSIS</h2>
<pre><code>plscompression(compression)</code></pre><h2>DESCRIPTION</h2>
<p>Set device-compression level. Only used for drivers that provide compression. This function, if used, should be invoked before a call to <b>plinit</b>(3plplot).</p>
<p>Redacted form: <b>plscompression(compression)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>compression</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The desired compression level. This is a device-dependent value. Currently only the jpeg and png devices use these values. For jpeg value is the jpeg quality which should normally be in the range 0-95. Higher values denote higher quality and hence larger image sizes. For png values are in the range -1 to 99. Values of 0-9 are taken as the compression level for zlib. A value of -1 denotes the default zlib compression level. Values in the range 10-99 are divided by 10 and then used as the zlib compression level. Higher compression levels correspond to greater compression and small file sizes at the expense of more computation.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
