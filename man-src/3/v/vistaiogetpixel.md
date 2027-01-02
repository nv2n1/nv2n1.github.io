---
title: "VistaIOGetPixel(3)"
name: "vistaiogetpixel"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiogetpixel/"
description: "VistaIOGetPixel, VistaIOSetPixel – get and set pixel values"
---

<p>VistaIOGetPixel, VistaIOSetPixel – get and set pixel values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIODouble VistaIOGetPixel (image, band, row, column)
VistaIOImage image;
int band, row, column;
void VistaIOSetPixel (image, band, row, column, value)
VistaIOImage image;
int band, row, column;
VistaIODouble value;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>image</i></dt> 
<dd>Specifies the image containing the pixel.</dd> 
<dt><i>band</i>, <i>row</i>, <i>column</i></dt> 
<dd>Specify the band, row, and column of the pixel.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the pixel's new value.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOGetPixel</b> fetches the value of the specified pixel and returns it as a <b>VistaIODouble</b>, casting it from the image's actual pixel representation if necessary.</p>
<p><b>VistaIOSetPixel</b> sets the specified pixel to <i>value</i>, casting it to the image's actual pixel representation if necessary.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOGetPixel</b> returns the value of the specified pixel.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOImage</b>(3),</p>
 <h2>NOTES</h2>
<p>If the image is known to have a particular pixel representation then the <b>VistaIOPixel</b> macro (see <b>VistaIOImage</b>(3)) can be used, instead, yielding greater efficiency.</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
