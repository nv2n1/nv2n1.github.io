---
title: "TIFFReadTile(3)"
name: "tiffreadtile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffreadtile/"
description: "TIFFReadTile – read and decode a tile of data from an open TIFF file"
---

<p>TIFFReadTile – read and decode a tile of data from an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>tmsize_t TIFFReadTile(TIFF *tif, void *buf, uint32_t x, uint32_t y, uint32_t z, uint16_t sample)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Return the data for the tile <i>containing</i> the specified coordinates. The data placed in <i>buf</i> are returned decompressed and, typically, in the native byte- and bit-ordering, but are otherwise packed (see further below). The buffer must be large enough to hold an entire tile of data. Applications should call the routine <b>TIFFTileSize()</b> to find out the size (in bytes) of a tile buffer. The <i>x</i> and <i>y</i> parameters are always used by <b>TIFFReadTile()</b>. The <i>z</i> parameter is used if the image is deeper than 1 slice (<b>ImageDepth</b> &gt; 1). The <i>sample</i> parameter is used only if data are organized in separate planes ( <b>PlanarConfiguration</b> = 2).</p> <h2>NOTES</h2>
<p>The library attempts to hide bit- and byte-ordering differences between the image and the native machine by converting data to the native machine order. Bit reversal is done if the <b>FillOrder</b> tag is opposite to the native machine bit order. 16- and 32-bit samples are automatically byte-swapped if the file was written with a byte order opposite to the native machine byte order.</p> <h2>RETURN VALUES</h2>
<p><b>TIFFReadTile()</b> returns -1 if it detects an error; otherwise the number of bytes in the decoded tile is returned.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>TIFFtile (3tiff), TIFFOpen (3tiff), TIFFReadEncodedTile (3tiff), TIFFReadRawTile (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
