---
title: "_TIFFauxiliary(3)"
name: "_tiffauxiliary"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_tiffauxiliary/"
description: "_TIFFauxiliary – auxiliary functions"
---

<p>_TIFFauxiliary – auxiliary functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>uint32_t _TIFFClampDoubleToUInt32(double val)</b></dt> 

</dl><dl> 
<dt><b>uint32_t _TIFFMultiply32(TIFF *tif, uint32_t first, uint32_t second, const char *where)</b></dt> 

</dl><dl> 
<dt><b>uint64_t _TIFFMultiply64(TIFF *tif, uint64_t first, uint64_t second, const char *where)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>_TIFFClampDoubleToUInt32()</b> clamps double values into the range of <b>uint32_t</b> (i.e. 0 .. 0xFFFFFFFF)</p>
<p><b>_TIFFMultiply32()</b> and <b>_TIFFMultiply64()</b> checks for an integer overflow of the multiplication result and return the multiplication result or <i>0</i> if an overflow would happen. The string <i>where</i> is printed in the error message in case an overflow happens and can be used to indicate where the function was called.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff),</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
