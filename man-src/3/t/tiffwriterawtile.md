---
title: "TIFFWriteRawTile(3)"
name: "tiffwriterawtile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffwriterawtile/"
description: "TIFFWriteRawTile – write a tile of raw data to an open TIFF file"
---

<p>TIFFWriteRawTile – write a tile of raw data to an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>tmsize_t TIFFWriteRawTile(TIFF *tif, uint32_t tile, void *buf, tmsize_t size)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Append <i>size</i> bytes of raw data to the specified tile.</p> <h2>RETURN VALUES</h2>
<p>-1 is returned if an error occurred. Otherwise, the value of <i>size</i> is returned.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p>
<p><b>%s: File not open for writing</b>:</p> <p>The file was opened for reading, not writing.</p><p><b>Can not write tiles to a stripped image</b>:</p> <p>The image is assumed to be organized in strips because neither of the <b>TileWidth</b> or <b>TileLength</b> tags have been set with <b>TIFFSetField()</b>.</p><p><b>%s: Must set &quot;ImageWidth&quot; before writing data</b>:</p> <p>The image's width has not be set before the first write. See <b>TIFFSetField()</b> for information on how to do this.</p><p><b>%s: Must set &quot;PlanarConfiguration&quot; before writing data</b>:</p> <p>The organization of data has not be defined before the first write. See <b>TIFFSetField()</b> for information on how to do this.</p><p><b>%s: No space for tile arrays</b>:</p> <p>There was not enough space for the arrays that hold tile offsets and byte counts.</p><p><b>%s: Specified tile %d out of range, max %d</b>:</p> <p>The specified tile is not valid according to the currently specified image dimensions.</p><h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFWriteEncodedTile (3tiff), TIFFWriteScanline (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
