---
title: "VistaIOReadImages(3)"
name: "vistaioreadimages"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioreadimages/"
description: "VistaIOReadImages – read a series of images from a stream"
---

<p>VistaIOReadImages – read a series of images from a stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio&gt;
#include &lt;vistaio.h&gt;
#include &lt;vistaio.h&gt;
int VistaIOReadImages (file, attributes, images)
FILE *file;
VistaIOAttrList *attributes;
VistaIOImage (*images)[];
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>Specifies the open stream from which the images should be read.</dd> 
<dt><i>attributes</i></dt> 
<dd>Returns a list of attributes read from the stream.</dd> 
<dt><i>images</i></dt> 
<dd>Returns a vector of pointers to images read.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOReadImages</b> reads a Vista data file from an open stream, collects the top-level images found, and returns the images separately from the file's other contents.</p>
<p>For backwards compatibility <b>VistaIOReadImages</b> will also recognize and read an image in the UBC image file format (IFF). If the first character read from the stream is ``I'', <b>VistaIOReadImages</b> uses <b>VistaIOReadUbcIff</b> to read and return a single UBC IFF image.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOReadImages</b> returns the number of images obtained, or 0 if an error is encountered. A vector of the images is allocated and returned via <i>images</i>. Any other objects found in the file are returned as an attribute list via <i>attributes</i>.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOReadFile</b>(3), <b>VistaIOReadObjects</b>(3), <b>VistaIOReadUbcIff</b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3), <br/> <b>VistaIOImage</b>(3)</p>
 <h2>DIAGNOSTICS</h2>
<p>Besides the following, any of the diagnostics produced by <b>VistaIOReadFile</b> may be generated.</p>
<dl> 
<dt>``No image objects present in stream.''</dt> 
<dd>No images were encountered in the specified stream.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
