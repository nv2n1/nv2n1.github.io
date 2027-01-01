---
title: "TIFFAccessTagMethods(3)"
name: "tiffaccesstagmethods"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffaccesstagmethods/"
description: "TIFFAccessTagMethods – provides read/write access to the TIFFTagMethods"
---

<p>TIFFAccessTagMethods – provides read/write access to the TIFFTagMethods</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>TIFFTagMethods *TIFFAccessTagMethods(TIFF *tif)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>This provides read/write access to the TIFFTagMethods within the TIFF structure to application code without giving access to the private TIFF structure.</p> <h2>DIAGNOSTICS</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
