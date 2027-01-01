---
title: "TIFFFlush(3)"
name: "tiffflush"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffflush/"
description: "TIFFFlush – flush pending writes to an open TIFF file"
---

<p>TIFFFlush – flush pending writes to an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFFlush(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFFlushData(TIFF *tif)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFFlush()</b> causes any pending writes for the specified file (including writes for the current directory) to be done. In normal operation this call is never needed—the library automatically does any flushing required.</p>
<p><b>TIFFFlushData()</b> flushes any pending image data for the specified file to be written out; directory-related data are not flushed. In normal operation this call is never needed—the library automatically does any flushing required.</p> <h2>RETURN VALUES</h2>
<p>0 is returned if an error is encountered, otherwise 1 is returned.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFWriteEncodedStrip (3tiff), TIFFWriteEncodedTile (3tiff), TIFFWriteRawStrip (3tiff), TIFFWriteRawTile (3tiff), TIFFWriteScanline (3tiff), TIFFWriteTile (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
