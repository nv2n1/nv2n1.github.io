---
title: "plsmem(3)"
name: "plsmem"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsmem/"
description: "plsmem – Set the memory area to be plotted (RGB)"
---

<p><b>plsmem</b> - Set the memory area to be plotted (RGB)</p> <h2>SYNOPSIS</h2>
<pre><code>plsmem(maxx, maxy, plotmem)</code></pre><h2>DESCRIPTION</h2>
<p>Set the memory area to be plotted (with the mem or memcairo driver) as the dev member of the stream structure. Also set the number of pixels in the memory passed in <i>plotmem</i>, which is a block of memory <i>maxy</i> by <i>maxx</i> by 3 bytes long, say: 480 x 640 x 3 (Y, X, RGB)</p>
<p>This memory will have to be freed by the user!</p>
<p>Redacted form: <b>plsmem(maxx, maxy, plotmem)</b></p>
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
