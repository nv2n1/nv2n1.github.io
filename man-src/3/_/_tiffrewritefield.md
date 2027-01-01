---
title: "_TIFFRewriteField(3)"
name: "_tiffrewritefield"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_tiffrewritefield/"
description: "_TIFFRewriteField – rewrite a field in the directory on disk"
---

<p>_TIFFRewriteField – rewrite a field in the directory on disk</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int _TIFFRewriteField(TIFF *tif, uint16_t tag, TIFFDataType in_datatype, tmsize_t count, void *data)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>_TIFFRewriteField()</b> Rewrite a field in the directory on disk without regard to updating the TIFF directory structure in memory. Currently only supported for field that already exist in the on-disk directory. Mainly used for updating stripoffset / stripbytecount values after the directory is already on disk.</p> <h2>RETURN VALUES</h2>
<p>Returns zero on failure, and one on success.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
