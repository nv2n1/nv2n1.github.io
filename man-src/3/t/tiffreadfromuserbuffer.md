---
title: "TIFFReadFromUserBuffer(3)"
name: "tiffreadfromuserbuffer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffreadfromuserbuffer/"
description: "TIFFReadFromUserBuffer – decode data using an user defined buffer"
---

<p>TIFFReadFromUserBuffer – decode data using an user defined buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFReadFromUserBuffer(TIFF *tif, uint32_t strile, void *inbuf, tmsize_t insize, void *outbuf, tmsize_t outsize)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Use the provided input buffer (<i>inbuf</i>, <i>insize</i>) and decompress it into (<i>outbuf</i>, <i>outsize</i>). This function replaces the use of <b>TIFFReadEncodedStrip()</b> / <b>TIFFReadEncodedTile()</b> when the user can provide the buffer for the input data, for example when he wants to avoid <b>libtiff</b> to read the strile offset/count values from the <b>StripOffsets</b> / <b>StripByteCounts</b> or <b>TileOffsets</b> / <b>TileByteCounts</b> arrays. <i>inbuf</i> content must be writable (if bit reversal is needed).</p> <h2>RETURN VALUES</h2>
<p>Returns 1 in case of success, 0 otherwise.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFReadRawStrip (3tiff), TIFFReadScanline (3tiff), TIFFReadEncodedStrip (3tiff), TIFFReadEncodedTile (3tiff), libtiff (3tiff),</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
