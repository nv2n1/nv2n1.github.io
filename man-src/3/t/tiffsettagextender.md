---
title: "TIFFSetTagExtender(3)"
name: "tiffsettagextender"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffsettagextender/"
description: "TIFFSetTagExtender – register the merge function for user defined tags as an extender callback with libtiff"
---

<p>TIFFSetTagExtender – register the merge function for user defined tags as an extender callback with libtiff</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>TIFFExtendProc TIFFSetTagExtender(TIFFExtendProc extender)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFSetTagExtender()</b> is used to register the merge function for user defined tags as an extender callback with <b>libtiff</b>. A brief description can be found at Defining Application Tags.</p>
<p><b>Note:</b></p> <p><b>TIFFSetTagExtender()</b> cannot be used to extend custom directories (for example EXIF, GPS or other custom directories). Only the TIFF directory can be extended with additional tags.</p><h2>SEE ALSO</h2>
<p>libtiff (3tiff), Defining New TIFF Tags (3tiff), TIFFMergeFieldInfo (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
