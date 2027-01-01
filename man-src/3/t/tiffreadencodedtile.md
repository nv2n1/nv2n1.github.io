---
title: "TIFFReadEncodedTile(3)"
name: "tiffreadencodedtile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffreadencodedtile/"
description: "TIFFReadEncodedTile – read and decode a tile of data from an open TIFF file"
---

<p>TIFFReadEncodedTile – read and decode a tile of data from an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>tmsize_t TIFFReadEncodedTile(TIFF *tif, uint32_t tile, void *buf, tmsize_t size)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Read the specified tile of data and place up to <i>size</i> bytes of decompressed information in the (user supplied) data buffer.</p> <h2>NOTES</h2>
<p>The value of <i>tile</i> is a &quot;raw tile number&quot;. That is, the caller must take into account whether or not the data are organized in separate planes (<b>PlanarConfiguration</b> = 2). <b>TIFFComputeTile()</b> automatically does this when converting an (x,y,z,sample) coordinate quadruple to a tile number. To read a full tile of data the data buffer should be at least as large as the value returned by <b>TIFFTileSize()</b>.</p>
<p>The library attempts to hide bit- and byte-ordering differences between the image and the native machine by converting data to the native machine order. Bit reversal is done if the <b>FillOrder</b> tag is opposite to the native machine bit order. 16- and 32-bit samples are automatically byte-swapped if the file was written with a byte order opposite to the native machine byte order.</p> <h2>RETURN VALUES</h2>
<p>The actual number of bytes of data that were placed in <i>buf</i> is returned; <b>TIFFReadEncodedTile()</b> returns -1 if an error was encountered.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFReadRawTile (3tiff), TIFFReadTile (3tiff), TIFFReadEncodedStrip (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
