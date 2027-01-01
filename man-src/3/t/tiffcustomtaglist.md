---
title: "TIFFCustomTagList(3)"
name: "tiffcustomtaglist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffcustomtaglist/"
description: "TIFFCustomTagList – returns information about the custom tag list"
---

<p>TIFFCustomTagList – returns information about the custom tag list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFGetTagListCount(TIFF *tif)</b></dt> 

</dl><dl> 
<dt><b>uint32_t TIFFGetTagListEntry(TIFF *tif, int tag_index)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFGetTagListCount()</b> returns the number of entries in the custom tag list.</p>
<p><b>TIFFGetTagListEntry()</b> returns the tag number of the (n.th - 1) entry within the custom tag list. If the <b>tag_index</b> is larger or equal to the number of entries in the tag list 0xFFFFFFFF <i>(=(uint32_t(-1))</i> is returned.</p> <h2>NOTE</h2>
<p>The known tags to <b>libtiff</b> are define as 'named' tags and a lot of them as <i>custom</i> tags. The custom tag definitions are handled in an internal custom tag list. This list can also be extended by adding tag definitions to that list, so that <b>libtiff</b> is aware of those tags. See Defining Application Tags</p> <h2>DIAGNOSTICS</h2>
<p>none</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff), TIFFOpen (3tiff), TIFFError (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
