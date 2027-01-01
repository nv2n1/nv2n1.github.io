---
title: "TIFFtile(3)"
name: "tifftile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tifftile/"
description: "TIFFtile – tile-related utility routines"
---

<p>TIFFtile – tile-related utility routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>void TIFFDefaultTileSize(TIFF *tif, uint32_t *tw, uint32_t *th)</b></dt> 

</dl><dl> 
<dt><b>tmsize_t TIFFTileSize(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFTileSize64(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>tmsize_t TIFFTileRowSize(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFTileRowSize64(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>tmsize_t TIFFVTileSize(TIFF *tif, uint32_t nrows)</b></dt> 

</dl><dl> 
<dt><b>uint64_t TIFFVTileSize64(TIFF *tif, uint32_t nrows)</b></dt> 

</dl><dl> 
<dt><b>uint32_t TIFFComputeTile(TIFF *tif, uint32_t x, uint32_t y, uint32_t z, uint16_t sample)</b></dt> 

</dl><dl> 
<dt><b>int TIFFCheckTile(TIFF *tif, uint32_t x, uint32_t y, uint32_t z, uint16_t sample)</b></dt> 

</dl><dl> 
<dt><b>uint32_t TIFFNumberOfTiles(TIFF *tif)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFDefaultTileSize()</b> returns the pixel width and height of a reasonable-sized tile; suitable for setting up the <b>TileWidth</b> and <b>TileLength</b> tags. If the <i>tw</i> and <i>th</i> values passed in are non-zero, then they are adjusted to reflect any compression-specific requirements. The returned width and height are constrained to be a multiple of 16 pixels to conform with the TIFF specification.</p>
<p><b>TIFFTileSize()</b> returns the equivalent size for a tile of data as it would be returned in a call to <b>TIFFReadTile()</b> or as it would be expected in a call to <b>TIFFWriteTile()</b>. <b>TIFFTileSize64()</b> returns a <b>uint64_t</b> number. If an error occurs, 0 is returned.</p>
<p><b>TIFFVTileSize()</b> returns the number of bytes in a row-aligned tile with <i>nrows</i> of data. <b>TIFFVTileSize64()</b> returns a <b>uint64_t</b> number. If an error occurs, 0 is returned.</p>
<p><b>TIFFTileRowSize()</b> returns the number of bytes of a row of data in a tile. <b>TIFFTileRowSize64()</b> returns a <b>uint64_t</b> number. If an error occurs, 0 is returned.</p>
<p><b>TIFFComputeTile()</b> returns the tile that contains the specified coordinates. A valid tile is always returned; out-of-range coordinate values are clamped to the bounds of the image. The <i>x</i> and <i>y</i> parameters are always used in calculating a tile. The <i>z</i> parameter is used if the image is deeper than 1 slice (<b>ImageDepth</b> &gt; 1). The <i>sample</i> parameter is used only if data are organized in separate planes (<b>PlanarConfiguration</b> = 2).</p>
<p><b>TIFFCheckTile()</b> returns a non-zero value if the supplied coordinates are within the bounds of the image and zero otherwise. The <i>x</i> parameter is checked against the value of the <b>ImageWidth</b> tag. The <i>y</i> parameter is checked against the value of the <b>ImageLength</b> tag. The <i>z</i> parameter is checked against the value of the <b>ImageDepth</b> tag (if defined). The <i>sample</i> parameter is checked against the value of the <b>SamplesPerPixel</b> parameter if the data are organized in separate planes.</p>
<p><b>TIFFNumberOfTiles()</b> returns the number of tiles in the image.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>TIFFReadEncodedTile (3tiff), TIFFReadRawTile (3tiff), TIFFReadTile (3tiff), TIFFWriteEncodedTile (3tiff), TIFFWriteRawTile (3tiff), TIFFWriteTile (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
