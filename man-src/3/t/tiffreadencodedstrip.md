---
title: "TIFFReadEncodedStrip(3)"
name: "tiffreadencodedstrip"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffreadencodedstrip/"
description: "TIFFReadEncodedStrip – read and decode a strip of data from an open TIFF file"
---

<p>TIFFReadEncodedStrip – read and decode a strip of data from an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>tmsize_t TIFFReadEncodedStrip(TIFF *tif, uint32_t strip, void *buf, tmsize_t size)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Read the specified strip of data and place up to <i>size</i> bytes of decompressed information in the (user supplied) data buffer.</p> <h2>NOTES</h2>
<p>The value of <i>strip</i> is a &quot;raw strip number&quot;. That is, the caller must take into account whether or not the data are organized in separate planes (<b>PlanarConfiguration</b> = 2). To read a full strip of data the data buffer should typically be at least as large as the number returned by <b>TIFFStripSize()</b>. If -1 is passed in the <i>size</i> parameter, the whole strip will be read. You should be sure you have enough space allocated for the buffer.</p>
<p>The library attempts to hide bit- and byte-ordering differences between the image and the native machine by converting data to the native machine order. Bit reversal is done if the <b>FillOrder</b> tag is opposite to the native machine bit order. 16- and 32-bit samples are automatically byte-swapped if the file was written with a byte order opposite to the native machine byte order.</p> <h2>RETURN VALUES</h2>
<p>The actual number of bytes of data that were placed in <i>buf</i> is returned; <b>TIFFReadEncodedStrip()</b> returns -1 if an error was encountered.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFReadRawStrip (3tiff), TIFFReadScanline (3tiff), TIFFReadEncodedTile (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
