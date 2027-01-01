---
title: "TIFFProcFunctions(3)"
name: "tiffprocfunctions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffprocfunctions/"
description: "TIFFProcFunctions – set TIFF processing functions"
---

<p>TIFFProcFunctions – set TIFF processing functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>TIFFCloseProc TIFFGetCloseProc(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>TIFFMapFileProc TIFFGetMapFileProc(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>TIFFReadWriteProc TIFFGetReadProc(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>TIFFSeekProc TIFFGetSeekProc(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>TIFFSizeProc TIFFGetSizeProc(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>TIFFUnmapFileProc TIFFGetUnmapFileProc(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>TIFFReadWriteProc TIFFGetWriteProc(TIFF *tif)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>The following routines return ?????? an open TIFF file.</p>
<p><b>TIFFGetCloseProc()</b> returns a pointer to file close method.</p>
<p><b>TIFFGetMapFileProc()</b> returns a pointer to memory mapping method.</p>
<p><b>TIFFGetReadProc()</b> returns a pointer to file read method.</p>
<p><b>TIFFGetSeekProc()</b> returns a pointer to file seek method.</p>
<p><b>TIFFGetSizeProc()</b> returns a pointer to file size requesting method.</p>
<p><b>TIFFGetUnmapFileProc()</b> returns a pointer to memory unmapping method.</p>
<p><b>TIFFGetWriteProc()</b> returns a pointer to file write method.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff), TIFFOpen (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
