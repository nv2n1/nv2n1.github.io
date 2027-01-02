---
title: "VistaIOWriteImages(3)"
name: "vistaiowriteimages"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiowriteimages/"
description: "VistaIOWriteImages – write a series of images to a stream"
---

<p>VistaIOWriteImages – write a series of images to a stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio&gt;
#include &lt;vistaio.h&gt;
#include &lt;vistaio.h&gt;
VistaIOBoolean VistaIOWriteImages (file, attributes, nimages, images)
FILE *file;
VistaIOAttrList attributes;
int nimages;
VistaIOImage images[nimages];
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>Specifies the open stream to which the images should be written.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies a list of attributes to be written to the stream.</dd> 
<dt><i>nimages</i></dt> 
<dd>Specifies the number of images to be written.</dd> 
<dt><i>images</i></dt> 
<dd>Specifies the images to be written.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOWriteImages</b> writes a series of images to an open stream as a Vista data file. Images <i>images</i>[0] through <i>images</i>[<i>nimages</i> - 1] are written, followed by any attributes in the list <i>attributes</i>. The <i>attributes</i> argument may be <small><b>NULL</b></small> if only images are to be written.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOWriteImages</b> returns <small><b>TRUE</b></small> if successful and <small><b>FALSE</b></small> otherwise. In the case of an error, data written to the stream may be incomplete.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOWriteFile</b>(3), <b>VistaIOWriteObjects</b>(3), <b>VistaIOWriteUbcIff</b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3), <br/> <b>VistaIOImage</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
