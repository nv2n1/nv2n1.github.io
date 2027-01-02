---
title: "VistaIOSameImage(3)"
name: "vistaiosameimage"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiosameimage/"
description: "VistaIOSameImageRange, VistaIOSameImageSize – test whether two images share certain properties"
---

<p>VistaIOSameImageRange, VistaIOSameImageSize – test whether two images share certain properties</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOBoolean VistaIOSameImageRange (image1, image2)
VistaIOImage image1, image2;
VistaIOBoolean VistaIOSameImageSize (image1, image2)
VistaIOImage image1, image2;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>image1</i>, <i>image2</i></dt> 
<dd>Specify the images whose properties are to be compared.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOSameImageRange</b> returns <small><b>TRUE</b></small> if <i>image1</i> and <i>image2</i> have the same number of bands, rows, and columns, and the same pixel representation; it returns <small><b>FALSE</b></small> otherwise.</p>
<p><b>VistaIOSameImageSize</b> returns <small><b>TRUE</b></small> if <i>image1</i> and <i>image2</i> have the same number of bands, rows, and columns; it returns <small><b>FALSE</b></small> otherwise.</p>
<p>Both are macros defined in <b>&lt;vistaio.h&gt;</b>.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOImage</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
