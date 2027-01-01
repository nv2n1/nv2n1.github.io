---
title: "TIFFbuffer(3)"
name: "tiffbuffer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffbuffer/"
description: "TIFFbuffer – I/O buffering control routines"
---

<p>TIFFbuffer – I/O buffering control routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFReadBufferSetup(TIFF *tif, void *buffer, tmsize_t size)</b></dt> 

</dl><dl> 
<dt><b>int TIFFWriteBufferSetup(TIFF *tif, void *buffer, tmsize_t size)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>The following routines are provided for client-control of the I/O buffers used by the library. Applications need never use these routines; they are provided only for &quot;intelligent clients&quot; that wish to optimize memory usage and/or eliminate potential copy operations that can occur when working with images that have data stored without compression.</p>
<p><b>TIFFReadBufferSetup()</b> sets up the data buffer used to read raw (encoded) data from a file. If the specified pointer is <b>NULL</b> (zero), then a buffer of the appropriate size is allocated. Otherwise the caller must guarantee that the buffer is large enough to hold any individual strip of raw data. <b>TIFFReadBufferSetup()</b> returns a non-zero value if the setup was successful and zero otherwise.</p>
<p><b>TIFFWriteBufferSetup()</b> sets up the data buffer used to write raw (encoded) data to a file. If the specified <i>size</i> is -1, then the buffer size is selected to hold a complete tile or strip, or at least 8 kilobytes, whichever is greater. If the specified <i>buffer</i> is <b>NULL</b> (zero), then a buffer of the appropriate size is dynamically allocated. <b>TIFFWriteBufferSetup()</b> returns a non-zero value if the setup was successful and zero otherwise.</p> <h2>DIAGNOSTICS</h2>
<p><b>%s: No space for data buffer at scanline %ld</b>:</p> <p><b>TIFFReadBufferSetup()</b> was unable to dynamically allocate space for a data buffer.</p><p><b>%s: No space for output buffer</b>:</p> <p><b>TIFFWriteBufferSetup()</b> was unable to dynamically allocate space for a data buffer.</p><h2>SEE ALSO</h2>
<p>libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
