---
title: "TIFFReadRawTile(3)"
name: "tiffreadrawtile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffreadrawtile/"
description: "TIFFReadRawTile – return an undecoded tile of data from an open TIFF file"
---

<p>TIFFReadRawTile – return an undecoded tile of data from an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>tmsize_t TIFFReadRawTile(TIFF *tif, uint32_t tile, void *buf, tmsize_t size)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Read the contents of the specified tile into the (user supplied) data buffer. Note that the value of <i>tile</i> is a &quot;raw tile number&quot;. That is, the caller must take into account whether or not the data is organized in separate planes (<b>PlanarConfiguration</b> = 2). <b>TIFFComputeTile()</b> automatically does this when converting an (x,y,z,sample) coordinate quadruple to a tile number. To read a full tile of data the data buffer should typically be at least as large as the value returned by <b>TIFFTileSize()</b>.</p> <h2>RETURN VALUES</h2>
<p>The actual number of bytes of data that were placed in <i>buf</i> is returned; <b>TIFFReadRawTile()</b> returns -1 if an error was encountered.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFReadEncodedTile (3tiff), TIFFReadTile (3tiff), TIFFtile (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
