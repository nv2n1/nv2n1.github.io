---
title: "TIFFMergeFieldInfo(3)"
name: "tiffmergefieldinfo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffmergefieldinfo/"
description: "TIFFMergeFieldInfo – add application-defined TIFF tags to the list of known libtiff tags"
---

<p>TIFFMergeFieldInfo – add application-defined TIFF tags to the list of known libtiff tags</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFMergeFieldInfo(TIFF *tif, const TIFFFieldInfo info[], uint32_t n)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFMergeFieldInfo()</b> is used to add application-defined TIFF tags to the list of known <b>libtiff</b> tags. A brief description is given at Defining Application Tags and a description of the <b>TIFFFieldInfo</b> array elements can be found at TIFFFFieldInfo definition.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff), Defining New TIFF Tags, TIFFSetTagExtender</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
