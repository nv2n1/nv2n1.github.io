---
title: "TIFFClose(3)"
name: "tiffclose"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffclose/"
description: "TIFFClose – close a previously opened TIFF file"
---

<p>TIFFClose – close a previously opened TIFF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>void TIFFClose(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>void TIFFCleanup(TIFF *tif)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFClose()</b> closes a file that was previously opened with <b>TIFFOpen()</b>. Any buffered data are flushed to the file, including the contents of the current directory (if modified); and all resources are reclaimed. <b>TIFFClose()</b> calls <b>TIFFCleanup()</b> and then the associated function to close the file handle.</p>
<p><b>TIFFCleanup()</b> is an auxiliary function to free the TIFF structure. The given structure will be completely freed, so you should save opened file handle and pointer to the close procedure in external variables before calling <b>TIFFCleanup()</b>, if you will need these ones to close the file. <b>TIFFCleanup()</b> calls <b>TIFFFlush()</b>, which stores all pending data in the file.</p>
<p><b>Note:</b></p> <p>Both functions have no return value. If you want to check whether the data has been successfully written to the file, you can call <b>TIFFFlush()</b>, which has a return value, before <b>TIFFClose()</b>.</p><h2>DIAGNOSTICS</h2>
<p>All error messages are directed to the <b>TIFFErrorExtR()</b> routine. Likewise, warning messages are directed to the <b>TIFFWarningExtR()</b> routine.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff), TIFFOpen (3tiff), TIFFError (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
