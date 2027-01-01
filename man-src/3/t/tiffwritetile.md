---
title: "TIFFWriteTile(3)"
name: "tiffwritetile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffwritetile/"
description: "TIFFWriteTile – encode and write a tile of data to an open TIFF file"
---

<p>TIFFWriteTile – encode and write a tile of data to an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><p>TIFFWriteTile - encode and write a tile of data to an open TIFF file</p><dl> 
<dt><b>tmsize_t TIFFWriteTile(TIFF *tif, void *buf, uint32_t x, uint32_t y, uint32_t z, uint16_t sample)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Write the data for the tile <i>containing</i> the specified coordinates. The data in <i>buf</i> are (potentially) compressed, and written to the indicated file, normally being appended to the end of the file. The buffer must be contain an entire tile of data. Applications should call the routine <b>TIFFTileSize()</b> to find out the size (in bytes) of a tile buffer. The <i>x</i> and <i>y</i> parameters are always used by <b>TIFFWriteTile()</b>. The <i>z</i> parameter is used if the image is deeper than 1 slice (<b>ImageDepth</b> &gt; 1). The <i>sample</i> parameter is used only if data are organized in separate planes (<b>PlanarConfiguration</b> = 2).</p> <h2>RETURN VALUES</h2>
<p><b>TIFFWriteTile()</b> returns -1 if it detects an error; otherwise the number of bytes in the tile is returned.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>TIFFtile (3tiff), TIFFOpen (3tiff), TIFFReadTile (3tiff), TIFFWriteScanline (3tiff), TIFFWriteEncodedTile (3tiff), TIFFWriteRawTile (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
