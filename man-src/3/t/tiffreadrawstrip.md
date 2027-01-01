---
title: "TIFFReadRawStrip(3)"
name: "tiffreadrawstrip"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffreadrawstrip/"
description: "TIFFReadRawStrip – return the undecoded contents of a strip of data from an open TIFF file"
---

<p>TIFFReadRawStrip – return the undecoded contents of a strip of data from an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>tmsize_t TIFFReadRawStrip(TIFF *tif, uint32_t strip, void *buf, tmsize_t size)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Read the contents of the specified strip into the (user supplied) data buffer. Note that the value of <i>strip</i> is a &quot;raw strip number&quot;. That is, the caller must take into account whether or not the data is organized in separate planes (<b>PlanarConfiguration</b> = 2). To read a full strip of data the data buffer should typically be at least as large as the number returned by <b>TIFFStripSize()</b>.</p> <h2>RETURN VALUES</h2>
<p>The actual number of bytes of data that were placed in <i>buf</i> is returned; <b>TIFFReadRawStrip()</b> returns -1 if an error was encountered.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFReadEncodedStrip (3tiff), TIFFReadScanline (3tiff), TIFFstrip (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
