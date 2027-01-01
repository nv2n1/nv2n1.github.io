---
title: "TIFFWriteScanline(3)"
name: "tiffwritescanline"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffwritescanline/"
description: "TIFFWriteScanline – write a scanline to an open TIFF file"
---

<p>TIFFWriteScanline – write a scanline to an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFWriteScanline(TIFF *tif, void *buf, uint32_t row, uint16_t sample)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Write data to a file at the specified row. The <i>sample</i> parameter is used only if data are organized in separate planes (<b>PlanarConfiguration</b> = 2). The data are assumed to be uncompressed and in the native bit- and byte-order of the host machine. The data written to the file is compressed according to the compression scheme of the current TIFF directory (see further below). If the current scanline is past the end of the current subfile, the <b>ImageLength</b> field is automatically increased to include the scanline (except for <b>PlanarConfiguration</b> = 2, where the <b>ImageLength</b> cannot be changed once the first data are written). If the <b>ImageLength</b> is increased, the <b>StripOffsets</b> and <b>StripByteCounts</b> fields are similarly enlarged to reflect data written past the previous end of image.</p> <h2>NOTES</h2>
<p>The library writes encoded data using the native machine byte order. Correctly implemented TIFF readers are expected to do any necessary byte-swapping to correctly process image data with <b>BitsPerSample</b> greater than 8. The library attempts to hide bit-ordering differences between the image and the native machine by converting data from the native machine order.</p>
<p>In C++ the <i>sample</i> parameter defaults to 0.</p>
<p>Once data are written to a file for the current directory, the values of certain tags may not be altered; see <b>TIFFSetField()</b> for more information.</p>
<p>It is not possible to write scanlines to a file that uses a tiled organization. The routine <b>TIFFIsTiled()</b> can be used to determine if the file is organized as tiles or strips.</p> <h2>RETURN VALUES</h2>
<p><b>TIFFWriteScanline()</b> returns -1 if it immediately detects an error and 1 for a successful write.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p>
<p><b>%s: File not open for writing</b>:</p> <p>The file was opened for reading, not writing.</p><p><b>&quot;Can not write scanlines to a tiled image&quot;</b>:</p> <p>An attempt was made to write a scanline to a tiled image. The image is assumed to be organized in tiles because the <b>TileWidth</b> and <b>TileLength</b> tags have been set with <b>TIFFSetField()</b>.</p><p><b>&quot;Compression algorithm does not support random access&quot;</b>:</p> <p>Data was written in a non-sequential order to a file that uses a compression algorithm and that has <b>RowsPerStrip</b> greater than one. That is, data in the image is to be stored in a compressed form, and with multiple rows packed into a strip. In this case, the library does not support random access to the data. The data should either be written as entire strips, sequentially by rows, or the value of <b>RowsPerStrip</b> should be set to one.</p><p><b>%s: Must set &quot;ImageWidth&quot; before writing data</b>:</p> <p>The image's width has not be set before the first write. See <b>TIFFSetField()</b> for information on how to do this.</p><p><b>%s: Must set &quot;PlanarConfiguration&quot; before writing data</b>:</p> <p>The organization of data has not be defined before the first write. See <b>TIFFSetField()</b> for information on how to do this.</p><p><b>Can not change &quot;ImageLength&quot; when using separate planes</b>:</p> <p>Separate image planes are being used (<b>PlanarConfiguration</b> = 2), but the number of rows has not been specified before the first write. The library supports the dynamic growth of an image only when data are organized in a contiguous manner (<b>PlanarConfiguration</b> = 1).</p><p><b>&quot;%d: Sample out of range, max %d&quot;</b>:</p> <p>The <i>sample</i> parameter was greater than the value of the <b>SamplesPerPixel</b> tag.</p><p><b>%s: No space for strip arrays</b>:</p> <p>There was not enough space for the arrays that hold strip offsets and byte counts.</p><h2>BUGS</h2>
<p>Writing subsampled YCbCR data does not work correctly because, for <b>PlanarConfiguration</b> = 2 the size of a scanline is not calculated on a per-sample basis, and for <b>PlanarConfiguration</b> = 1 the library does not pack the block-interleaved samples.</p> <h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFWriteEncodedStrip (3tiff), TIFFWriteRawStrip (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
