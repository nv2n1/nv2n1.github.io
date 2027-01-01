---
title: "TIFFReadScanline(3)"
name: "tiffreadscanline"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffreadscanline/"
description: "TIFFReadScanline – read and decode a scanline of data from an open TIFF file"
---

<p>TIFFReadScanline – read and decode a scanline of data from an open TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFReadScanline(TIFF *tif, void *buf, uint32_t row, uint16_t sample)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Read the data for the specified row into the (user supplied) data buffer <i>buf</i>. The data are returned decompressed and, in the native byte- and bit-ordering, but are otherwise packed (see further below). The buffer must be large enough to hold an entire scanline of data. Applications should call the routine <b>TIFFScanlineSize()</b> to find out the size (in bytes) of a scanline buffer. The <i>row</i> parameter is always used by <b>TIFFReadScanline()</b>; the <i>sample</i> parameter is used only if data are organized in separate planes (<b>PlanarConfiguration</b> = 2).</p> <h2>NOTES</h2>
<p>The library attempts to hide bit- and byte-ordering differences between the image and the native machine by converting data to the native machine order. Bit reversal is done if the <b>FillOrder</b> tag is opposite to the native machine bit order. 16- and 32-bit samples are automatically byte-swapped if the file was written with a byte order opposite to the native machine byte order,</p>
<p>In C++ the <i>sample</i> parameter defaults to 0.</p> <h2>RETURN VALUES</h2>
<p><b>TIFFReadScanline()</b> returns -1 if it detects an error; otherwise 1 is returned.</p> <h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine.</p>
<p><b>&quot;Compression algorithm does not support random access&quot;</b>:</p> <p>Data was requested in a non-sequential order from a file that uses a compression algorithm and that has <b>RowsPerStrip</b> greater than one. That is, data in the image is stored in a compressed form, and with multiple rows packed into a strip. In this case, the library does not support random access to the data. The data should either be accessed sequentially, or the file should be converted so that each strip is made up of one row of data.</p><h2>BUGS</h2>
<p>Reading subsampled YCbCR data does not work correctly because, for <b>PlanarConfiguration</b> = 2, the size of a scanline is not calculated on a per-sample basis, and for <b>PlanarConfiguration</b> = 1, the library does not unpack the block-interleaved samples; use the strip- and tile-based interfaces to read these formats.</p> <h2>SEE ALSO</h2>
<p>TIFFOpen (3tiff), TIFFReadEncodedStrip (3tiff), TIFFReadRawStrip (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
