---
title: "TIFFWriteEncodedTile(3)"
name: "tiffwriteencodedtile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffwriteencodedtile/"
description: "TIFFWriteEncodedTile – compress and write a tile of data to an open TIFF file"
---

<p>TIFFWriteEncodedTile – compress and write a tile of data to an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>tmsize_t TIFFWriteEncodedTile(TIFF *tif, uint32_t tile, void *buf, tmsize_t size)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Compress <i>size</i> bytes of raw data from <i>buf</i> and <b>append</b> the result to the end of the specified tile. Note that the value of <i>tile</i> is a &quot;raw tile number&quot;. That is, the caller must take into account whether or not the data are organized in separate planes (<b>PlanarConfiguration</b> = 2). <b>TIFFComputeTile()</b> automatically does this when converting an (x,y,z,sample) coordinate quadruple to a tile number.</p> <h2>NOTES</h2>
<p>The library writes encoded data using the native machine byte order. Correctly implemented TIFF readers are expected to do any necessary byte-swapping to correctly process image data with <b>BitsPerSample</b> greater than 8.</p> <h2>RETURN VALUES</h2>
<p>-1 is returned if an error was encountered. Otherwise, the value of <i>size</i> is returned.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p>
<p><b>%s: File not open for writing</b>:</p> <p>The file was opened for reading, not writing.</p><p><b>Can not write tiles to a stripped image</b>:</p> <p>The image is assumed to be organized in strips because neither of the <b>TileWidth</b> or <b>TileLength</b> tags have been set with <b>TIFFSetField()</b>.</p><p><b>%s: Must set &quot;ImageWidth&quot; before writing data</b>:</p> <p>The image's width has not been set before the first write. See <b>TIFFSetField()</b> for information on how to do this.</p><p><b>%s: Must set &quot;PlanarConfiguration&quot; before writing data</b>:</p> <p>The organization of data has not be defined before the first write. See <b>TIFFSetField()</b> for information on how to do this.</p><p><b>%s: No space for tile arrays&quot;</b>:</p> <p>There was not enough space for the arrays that hold tile offsets and byte counts.</p><h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFWriteTile (3tiff), TIFFWriteRawTile (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
