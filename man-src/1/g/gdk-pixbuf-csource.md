---

title: "gdk-pixbuf-csource(1)"
name: "gdk-pixbuf-csource"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdk-pixbuf-csource/"
description: "gdk-pixbuf-csource – C code generation utility for GdkPixbuf images"
---

<p>gdk-pixbuf-csource - C code generation utility for GdkPixbuf images</p> <h2>SYNOPSIS</h2>
<pre><code>gdk-pixbuf-csource [OPTIONS...] &lt;IMAGE&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gdk-pixbuf-csource</b> is a small utility that generates C code containing images, useful for compiling images directly into programs.</p>
<p><b>gdk-pixbuf-csource</b> either takes as input one image file name to generate code for, or, using the <b>--build-list</b> option, a list of (<b>name</b>, <b>image</b>) pairs to generate code for a list of images into named variables.</p>
<p>This tool is mostly meant to be used for backward compatibility. Newly written applications and libraries should use GResource to embed image assets in their binary.</p> <h2>OPTIONS</h2>
<p><b>--stream</b></p> <p>Generate pixbuf data stream: a single string containing a serialized <b>GdkPixdata</b> structure in network byte order.</p><p><b>--struct</b></p> <p>Generate <b>GdkPixdata</b> structure; your code needs the <b>GdkPixdata</b> structure definition from <b>gdk-pixdata.h</b>.</p><p><b>--macros</b></p> <p>Generate <b>*_ROWSTRIDE</b>, <b>*_WIDTH</b>, <b>*_HEIGHT</b>, <b>*_BYTES_PER_PIXEL</b> and <b>*_RLE_PIXEL_DATA</b> or <b>*_PIXEL_DATA</b> macro definitions for the image.</p><p><b>--rle</b></p> <p>Enables run-length encoding for the generated pixel data (default).</p><p><b>--raw</b></p> <p>Disables run-length encoding for the generated pixel data.</p><p><b>--extern</b></p> <p>Generate extern symbols.</p><p><b>--static</b></p> <p>Generate static symbols (default).</p><p><b>--decoder</b></p> <p>Provide a <b>*_RUN_LENGTH_DECODE(image_buf, rle_data, size, bpp)</b> macro definition to decode run-length encoded image data.</p><p><b>--name=identifier</b></p> <p>Specifies the identifier name (prefix) for the generated variables or macros (useful only if <b>--build-list</b> was not specified).</p><p><b>--build-list</b></p> <p>Enables (<b>name</b>, <b>image</b>) pair parsing mode.</p><p><b>-h, --help</b></p> <p>Prints a brief help and exit.</p><p><b>-v, --version</b></p> <p>Prints the tool version and exit.</p><p><b>--g-fatal-warnings</b></p> <p>Makes warnings fatal, and causes the program to abort.</p><h2>SEE ALSO</h2>
<p>The <b>GdkPixbuf</b> documentation, shipped by gdk-pixbuf, and also available online on docs.gtk.org &lt;https://docs.gtk.org/gdk-pixbuf/&gt;.</p> <h2>BUGS</h2>
<p>The runlength encoder gets out of sync with the pixel boundaries, since it includes the rowstride padding in the encoded stream. Furthermore, it generates pixbufs with suboptimal rowstride in some cases.</p>
