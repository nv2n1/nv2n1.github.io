---
title: "TIFFstrip(3)"
name: "tiffstrip"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffstrip/"
description: "TIFFstrip – strip-related utility routines"
---

<p>TIFFstrip – strip-related utility routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>uint32_t TIFFDefaultStripSize(TIFF *tif, uint32_t estimate)</b></dt> 

</dl><dl> 
<dt><b>tmsize_t TIFFStripSize(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFStripSize64(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>tmsize_t TIFFVStripSize(TIFF *tif, uint32_t nrows)</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFVStripSize64(TIFF *tif, uint32_t nrows)</b></dt> 

</dl><dl> 
<dt><b>tmsize_t TIFFRawStripSize(TIFF *tif, uint32_t strip)</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFRawStripSize64(TIFF *tif, uint32_t strip)</b></dt> 

</dl><dl> 
<dt><b>uint32_t TIFFComputeStrip(TIFF *tif, uint32_t row, uint16_t sample)</b></dt> 

</dl><dl> 
<dt><b>uint32_t TIFFNumberOfStrips(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>int TIFFSetupStrips(TIFF *tif)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFDefaultStripSize()</b> returns the number of rows for a reasonable-sized strip according to the current settings of the <b>ImageWidth</b>, <b>BitsPerSample</b> and <b>SamplesPerPixel</b>, tags and any compression-specific requirements. If the <i>estimate</i> parameter, sf non-zero, then it is taken as an estimate of the desired strip size and adjusted according to any compression-specific requirements. The value returned by this function is typically used to define the <b>RowsPerStrip</b> tag. In lieu of any unusual requirements <b>TIFFDefaultStripSize</b> tries to create strips that have approximately 8 kilobytes of uncompressed data.</p>
<p><b>TIFFStripSize()</b> returns the equivalent size for a strip of data as it would be returned in a call to <b>TIFFReadEncodedStrip()</b> or as it would be expected in a call to <b>TIFFWriteEncodedStrip()</b>. If an error occurs, 0 is returned.</p>
<p><b>TIFFStripSize64()</b> returns the equivalent size for a strip of data as <b>uint64_t</b>. If an error occurs, 0 is returned.</p>
<p><b>TIFFVStripSize()</b> returns the number of bytes in a strip with <i>nrows</i> rows of data. If an error occurs, 0 is returned.</p>
<p><b>TIFFVStripSize64()</b> returns the number of bytes in a strip with <i>nrows</i> rows of data as <b>uint64_t</b>. If an error occurs, 0 is returned.</p>
<p><b>TIFFRawStripSize()</b> returns the number of bytes in a raw strip (i.e. not decoded). If an error occurs, 0xFFFFFFFF <i>(=(tmsize_t(-1))</i> is returned.</p>
<p><b>TIFFRawStripSize64()</b> returns the number of bytes in a raw strip as <b>uint64_t</b>. If an error occurs, 0xFFFFFFFF <i>(=(uint64_t(-1))</i> is returned.</p>
<p><b>TIFFComputeStrip()</b> returns the strip that contains the specified coordinates. A valid strip is always returned; out-of-range coordinate values are clamped to the bounds of the image. The <i>row</i> parameter is always used in calculating a strip. The <i>sample</i> parameter is used only if data are organized in separate planes (<b>PlanarConfiguration</b> = 2).</p>
<p><b>TIFFNumberOfStrips()</b> returns the number of strips in the image.</p>
<p><b>TIFFSetupStrips()</b> setup or reset strip parameters and strip array memory.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>TIFFReadEncodedStrip (3tiff), TIFFReadRawStrip (3tiff), TIFFWriteEncodedStrip (3tiff), TIFFWriteRawStrip (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
