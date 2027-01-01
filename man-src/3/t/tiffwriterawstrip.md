---
title: "TIFFWriteRawStrip(3)"
name: "tiffwriterawstrip"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffwriterawstrip/"
description: "TIFFWriteRawStrip – write a strip of raw data to an open TIFF file"
---

<p>TIFFWriteRawStrip – write a strip of raw data to an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>tmsize_t TIFFWriteRawStrip(TIFF *tif, uint32_t strip, void *buf, tmsize_t size)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Append <i>size</i> bytes of raw data to the specified strip.</p> <h2>NOTES</h2>
<p>The strip number must be valid according to the current settings of the <b>ImageLength</b> and <b>RowsPerStrip</b> tags. An image may be dynamically grown by increasing the value of <b>ImageLength</b> prior to each call to <b>TIFFWriteRawStrip()</b>.</p> <h2>RETURN VALUES</h2>
<p>-1 is returned if an error occurred. Otherwise, the value of <i>size</i> is returned.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p>
<p><b>%s: File not open for writing</b>:</p> <p>The file was opened for reading, not writing.</p><p><b>Can not write scanlines to a tiled image</b>:</p> <p>The image is assumed to be organized in tiles because the <b>TileWidth</b> and <b>TileLength</b> tags have been set with <b>TIFFSetField()</b>.</p><p><b>%s: Must set &quot;ImageWidth&quot; before writing data</b>:</p> <p>The image's width has not be set before the first write. See <b>TIFFSetField()</b> for information on how to do this.</p><p><b>%s: Must set &quot;PlanarConfiguration&quot; before writing data</b>:</p> <p>The organization of data has not be defined before the first write. See <b>TIFFSetField()</b> for information on how to do this.</p><p><b>%s: No space for strip arrays&quot;</b>:</p> <p>There was not enough space for the arrays that hold strip offsets and byte counts.</p><p><b>%s: Strip %d out of range, max %d</b>:</p> <p>The specified strip is not a valid strip according to the currently specified image dimensions.</p><h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFWriteEncodedStrip (3tiff), TIFFWriteScanline (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
