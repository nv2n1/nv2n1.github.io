---
title: "plsmema(3)"
name: "plsmema"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsmema/"
description: "plsmema – Set the memory area to be plotted (RGBA)"
---

<p><b>plsmema</b> - Set the memory area to be plotted (RGBA)</p> <h2>SYNOPSIS</h2>
<pre><code>plsmema(maxx, maxy, plotmem)</code></pre><h2>DESCRIPTION</h2>
<p>Set the memory area to be plotted (with the memcairo driver) as the dev member of the stream structure. Also set the number of pixels in the memory passed in <i>plotmem</i>, which is a block of memory <i>maxy</i> by <i>maxx</i> by 4 bytes long, say: 480 x 640 x 4 (Y, X, RGBA)</p>
<p>This memory will have to be freed by the user!</p>
<p>Redacted form: <b>plsmema(maxx, maxy, plotmem)</b></p>
<p>This function is not used in any examples.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>maxx</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Size of memory area in the X coordinate.</dd> 
<dt><i>maxy</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Size of memory area in the Y coordinate.</dd> 
<dt><i>plotmem</i> (<b>PLPointer</b>(3plplot), input)</dt> 
<dd>Pointer to the beginning of a user-supplied writeable memory area.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
