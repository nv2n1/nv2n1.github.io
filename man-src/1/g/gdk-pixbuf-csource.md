---

title: "gdk-pixbuf-csource(1)"
name: "gdk-pixbuf-csource"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdk-pixbuf-csource/"
description: "gdk-pixbuf-csource – C code generation utility for GdkPixbuf images"
---

<p> gdk-pixbuf-csource &#8211; C code generation utility for GdkPixbuf images </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>gdk-pixbuf-csource</code> [OPTION&#8230;] [IMAGE]</dt>
<dt> <code>gdk-pixbuf-csource</code> [OPTION&#8230;] &#8211;build-list [[NAME]&nbsp;[IMAGE]&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>gdk-pixbuf-csource</code></p>
<dd>is a small utility that generates C code containing images, useful for compiling images directly into programs. </dd>
<p> <code>gdk-pixbuf-csource</code> either takes as input one image file name to generate code for, or, using the <code>--build-list</code> option, a list of (<i>name</i>, <i>image</i>) pairs to generate code for a list of images into named variables.</p>
<h2>OPTIONS</h2>
<p> <code>--stream</code></p>
<dl>
<dd> Generate pixbuf data stream (a single string containing a serialized GdkPixdata structure in network byte order).</dd></dl>
<p> <code>--struct</code></p>
<dl>
<dd> Generate GdkPixdata structure (needs the GdkPixdata structure definition from gdk-pixdata.h).</dd></dl>
<p> <code>--macros</code></p>
<dl>
<dd> Generate *_ROWSTRIDE, *_WIDTH, *_HEIGHT, *_BYTES_PER_PIXEL and *_RLE_PIXEL_DATA or *_PIXEL_DATA macro definitions for the image.</dd></dl>
<p> <code>--rle</code></p>
<dl>
<dd> Enables run-length encoding for the generated pixel data (default).</dd></dl>
<p> <code>--raw</code></p>
<dl>
<dd> Disables run-length encoding for the generated pixel data.</dd></dl>
<p> <code>--extern</code></p>
<dl>
<dd> Generate extern symbols.</dd></dl>
<p> <code>--static</code></p>
<dl>
<dd> Generate static symbols (default).</dd></dl>
<p> <code>--decoder</code></p>
<dl>
<dd> Provide a *_RUN_LENGTH_DECODE(image_buf, rle_data, size, bpp) macro definition to decode run-length encoded image data.</dd></dl>
<p> <code>--name=identifier</code></p>
<dl>
<dd> Specifies the identifier name (prefix) for the generated variables or macros (useful only if <code>--build-list</code> was not specified).</dd></dl>
<p> <code>--build-list</code></p>
<dl>
<dd> Enables (<i>name</i>, <i>image</i>) pair parsing mode.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Print brief help and exit.</dd></dl>
<p> <code>-v</code>, <code>--version</code></p>
<dl>
<dd> Print version and exit.</dd></dl>
<p> <code>--g-fatal-warnings</code></p>
<dl>
<dd> Make warnings fatal (causes the program to abort).</dd></dl>
<h2>SEE ALSO</h2>
<p> The GdkPixbuf documentation, shipped with the Gtk+ distribution, available from m[blue]<code><a rel="nofollow" href="http://www.gtk.org">www.gtk.org</a></code>m[][1].</p>
<h2>BUGS</h2>
<p> The runlength encoder gets out of sync with the pixel boundaries, since it includes the rowstride padding in the encoded stream. Furthermore, it generates pixbufs with suboptimal rowstride in some cases.</p>
<h2>NOTES</h2>
<dl>
<dt> 1.</dt>
<dd> <a rel="nofollow" href="http://www.gtk.org">www.gtk.org</a></dd>
<dl>
<dd> <a rel="nofollow" href="http://www.gtk.org">http://www.gtk.org</a></dd></dl>
</dl>
