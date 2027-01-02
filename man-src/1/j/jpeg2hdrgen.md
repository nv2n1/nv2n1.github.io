---
title: "jpeg2hdrgen(1)"
name: "jpeg2hdrgen"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jpeg2hdrgen/"
description: "jpeg2hdrgen – Parse EXIF information in given JPEG files and output a hdrgen script for generation of HDR images."
---

<p>jpeg2hdrgen – Parse EXIF information in given JPEG files and output a hdrgen script for generation of HDR images.</p>
 <h2>SYNOPSIS</h2>
<pre><code>jpeg2hdrgen &lt;file1.jpg&gt; [&lt;file2.jpg&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This program can be used to automatically create a hdrgen script for use with software creating HDR images. The exposure information is extracted from EXIF data contained in jpeg images created using digital cameras.</p>
<p>If this script doesn't recognise the exposure settings from the images taken by your camera, send me an output of a `jhead your_image.jpg` program.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>jpeg2hdrgen IMG_0001.JPG IMG_0002.JPG IMG_0003.JPG &gt; sample.hdrgen</dt> 
<dd> <p>Creates a sample.hdrgen script for given images.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsinhdrgen</b>(1) <b>pfshdrcalibrate</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to Grzegorz Krawczyk &lt;gkrawczyk@users.sourceforge.net&gt;.</p>
