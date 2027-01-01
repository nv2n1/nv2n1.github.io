---
title: "TIFFStrileQuery(3)"
name: "tiffstrilequery"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffstrilequery/"
description: "TIFFStrileQuery – get strile byte count and offset"
---

<p>TIFFStrileQuery – get strile byte count and offset</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>uint64_t TIFFGetStrileByteCount(TIFF *tif, uint32_t strile);</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFGetStrileOffset(TIFF *tif, uint32_t strile);</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFGetStrileByteCountWithErr(TIFF *tif, uint32_t strile, int *pbErr);</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFGetStrileOffsetWithErr(TIFF *tif, uint32_t strile, int *pbErr);</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Make defer strile offset/bytecount loading available at runtime and add per-strile offset/bytecount loading capabilities. Part of this commit makes the behaviour that was previously met when <b>libtiff</b> was compiled with <b>-DDEFER_STRILE_LOAD</b> available for default builds.</p>
<p>When specifying the new <b>D</b> (Deferred) <b>TIFFOpen()</b> flag, the loading of strile offset/bytecount is deferred. In that mode, the <b>StripOffsets</b> / <b>StripByteCounts</b> or <b>TileOffsets</b> / <b>TileByteCounts</b> arrays are only loaded when first accessed. This can speed-up the opening of files stored on the network when just metadata retrieval is needed.</p>
<p>Another addition is the capability of loading only the values of the offset/bytecount of the strile of interest instead of the whole array. This is enabled with the new <b>O</b> (Ondemand) flag of <b>TIFFOpen()</b> (which implies <b>D</b>).</p>
<p>The public <b>TIFFGetStrileOffset()</b>, <b>TIFFGetStrileOffsetWithErr()</b>, <b>TIFFGetStrileByteCount()</b> and <b>TIFFGetStrileByteCountWithErr()</b> functions have been added to API. They are of particular interest when using sparse files (with <b>offset == bytecount == 0</b>) and you want to detect if a strile is present or not without decompressing the data, or updating an existing sparse file.</p>
<p><b>TIFFGetStrileByteCount()</b> returns the value of the TileByteCounts / StripByteCounts array for the specified tile/strile.</p>
<p><b>TIFFGetStrileByteCountWithErr()</b> additionally provides <i>pbErr</i> as an <i>int</i> pointer to an error return variable, which is set to &quot;0&quot; for successful return or to &quot;1&quot; for an error return.</p>
<p><b>TIFFGetStrileOffset()</b> returns the value of the TileOffsets / StripOffsets array for the specified tile/strile.</p>
<p><b>TIFFGetStrileOffsetWithErr()</b> additionally provides <i>pbErr</i> as an <i>int</i> pointer to an error return variable, which is set to &quot;0&quot; for successful return or to &quot;1&quot; for an error return.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine. Likewise, warning messages are directed to the <b>TIFFWarningExtR()</b> routine.</p> <h2>NOTE</h2>
<p>This functionality was introduced with libtiff 4.1.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff), TIFFOpen (3tiff), TIFFDeferStrileArrayWriting (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
