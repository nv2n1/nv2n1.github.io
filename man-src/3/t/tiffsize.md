---
title: "TIFFsize(3)"
name: "tiffsize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffsize/"
description: "TIFFsize – return the size of various items associated with an open TIFF file"
---

<p>TIFFsize – return the size of various items associated with an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>tmsize_t TIFFRasterScanlineSize(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFRasterScanlineSize64(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>tmsize_t TIFFScanlineSize(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFScanlineSize64(TIFF *tif)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFScanlineSize()</b> returns the size in bytes of a row of data as it would be returned in a call to <b>TIFFReadScanline()</b>, or as it would be expected in a call to <b>TIFFWriteScanline()</b>. Note that this number may be 1/samples-per-pixel if data is stored as separate planes. The <i>ScanlineSize</i> in case of YCbCrSubsampling is defined as the strip size divided by the strip height, i.e. the size of a pack of vertical subsampling lines divided by vertical subsampling. It should thus make sense when multiplied by a multiple of vertical subsampling. <b>TIFFScanlineSize64()</b> returns the size as <b>uint64_t</b>.</p>
<p><b>TIFFRasterScanlineSize()</b> returns the size in bytes of a complete decoded and packed raster scanline. Note that this value may be different from the value returned by <b>TIFFScanlineSize()</b> if data is stored as separate planes. <b>TIFFRasterScanlineSize64()</b> returns the size as <b>uint64_t</b>.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFReadScanline (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
