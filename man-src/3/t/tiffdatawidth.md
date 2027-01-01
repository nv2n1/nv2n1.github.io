---
title: "TIFFDataWidth(3)"
name: "tiffdatawidth"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffdatawidth/"
description: "TIFFDataWidth – get the size of TIFF data types"
---

<p>TIFFDataWidth – get the size of TIFF data types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFDataWidth(TIFFDataType type)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFDataWidth()</b> returns the size of <i>type</i> within TIFF file in bytes. Currently following data types are supported:</p> <ul> <li><b>TIFF_BYTE</b></li> <li><b>TIFF_ASCII</b></li> <li><b>TIFF_SBYTE</b></li> <li><b>TIFF_UNDEFINED</b></li> <li><b>TIFF_SHORT</b></li> <li><b>TIFF_SSHORT</b></li> <li><b>TIFF_LONG</b></li> <li><b>TIFF_SLONG</b></li> <li><b>TIFF_FLOAT</b></li> <li><b>TIFF_IFD</b></li> <li><b>TIFF_RATIONAL</b></li> <li><b>TIFF_SRATIONAL</b></li> <li><b>TIFF_DOUBLE</b></li> <li><b>TIFF_LONG8</b></li> <li><b>TIFF_SLONG8</b></li> <li><b>TIFF_IFD8</b></li>
</ul><h2>RETURN VALUES</h2>
<p><b>TIFFDataWidth()</b> returns a number of bytes occupied by the item of given type within the TIFF file. 0 returned when unknown data type supplied.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
