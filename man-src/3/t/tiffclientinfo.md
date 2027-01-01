---
title: "TIFFClientInfo(3)"
name: "tiffclientinfo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffclientinfo/"
description: "TIFFClientInfo – provides a method to hand over user defined data from one routine to another"
---

<p>TIFFClientInfo – provides a method to hand over user defined data from one routine to another</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>void *TIFFGetClientInfo(TIFF *tif, const char *name)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSetClientInfo(TIFF *tif, void *data, const char *name)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>The <i>clientinfo</i> linked list provides a method to hand over user defined data from one routine to another via the internal <b>tif</b> storage of the <b>libtiff</b> library.</p>
<p><b>TIFFGetClientInfo()</b> returns a pointer to the data of the named entry in the clientinfo-list. If the <i>name</i> is not found <b>NULL</b> is returned.</p>
<p><b>TIFFSetClientInfo()</b> adds or replaces an entry in the clientinfo-list with the <i>name</i> and the pointer to the <i>data</i> provided by the caller.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff),</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
