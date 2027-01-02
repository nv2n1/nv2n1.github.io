---
title: "VistaIOCreateImage(3)"
name: "vistaiocreateimage"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiocreateimage/"
description: "VistaIOCreateImage, VistaIOCreateImageLike – allocate memory for an image"
---

<p>VistaIOCreateImage, VistaIOCreateImageLike – allocate memory for an image</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOImage VistaIOCreateImage (nbands, nrows, ncolumns, pixel_repn)
int nbands, nrows, ncolumns;
VistaIORepnKind pixel_repn;

VistaIOImage VistaIOCreateImageLike (src)
VistaIOImage src;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>nbands</i></dt> 
<dd>Specifies the number of bands in the new image.</dd> 
<dt><i>nrows</i></dt> 
<dd>Specifies the number of rows in the new image.</dd> 
<dt><i>ncolumns</i></dt> 
<dd>Specifies the number of columns in the new image.</dd> 
<dt><i>pixel_repn</i></dt> 
<dd>Specifies the representation of pixels in the new image. It must be one of <b>VistaIOBitRepn</b>, <b>VistaIOUByteRepn</b>, <b>VistaIOSByteRepn</b>, <b>VistaIOShortRepn</b>, <b>VistaIOLongRepn</b>, <b>VistaIOFloatRepn</b>, or <b>VistaIODoubleRepn</b>.</dd> 
<dt><i>src</i></dt> 
<dd>Specifies an image having the properties desired of the new image.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOCreateImage</b> allocates memory for a new image with the specified properties. Fields of the new image structure are initialized, as are the image's row and band indices. Its pixel values, however, are not initialized. The new image is given an empty attribute list. The size of its frame band interpretation dimension (<b>nframes</b>) is set to <i>nbands</i>; its other band interpretation dimensions (<b>nviewpoints</b>, <b>ncolors</b>, and <b>ncomponents</b>) are set to 1.</p>
<p><b>VistaIOCreateImageLike</b> allocates memory for a new image with the same properties as <i>src</i> (same pixel representation, and same numbers of bands, rows, and columns). Fields of the new image structure are initialized, as are the image's row and band indices. Its pixel values, however, are not initialized. The new image is given a copy of <i>src</i>'s attribute list, and the sizes of its band interpretation dimensions (<b>nframes</b>, ..., <b>ncomponents</b>) are set identical to those of <i>src</i>.</p> <h2>RETURN VALUES</h2>
<p>If successful, these routines return a pointer to the newly-allocated image structure. Otherwise, ther return <small><b><b>NULL</b></b></small></p> <h2>SEE ALSO</h2>
<p><b>VistaIODestroyImage</b>(3), <b>VistaIOImage</b>(3)</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``Invalid number of <i>dimension</i>: <i>value</i>.''</dt> 
<dd><i>Dimension </i> is ``bands'', ``rows'', or ``columns''. An inappropriate value, <i>value</i>, was specified for that dimension.</dd> 
<dt>``Invalid pixel representation: <i>repn</i>.''</dt> 
<dd>The representation kind specified is not one of the valid pixel representations.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
