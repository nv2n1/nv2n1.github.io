---
title: "VistaIOCopyImage(3)"
name: "vistaiocopyimage"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiocopyimage/"
description: "VistaIOCopyImage – copy an image"
---

<p>VistaIOCopyImage – copy an image</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOImage VistaIOCopyImagePixels (src, dest, band)
VistaIOImage src, dest;
VistaIOBand band;

VistaIOImage VistaIOCopyImageAttrs (src, dest)
VistaIOImage src, dest;
VistaIOImage VistaIOCopyImage (src, dest, band)
VistaIOImage src, dest; VistaIOBand band;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>Specifies the source image.</dd> 
<dt><i>dest</i></dt> 
<dd>May specify a destination image; or may be <small><b>NULL</b></small> to indicate that a new destination image should be created.</dd> 
<dt><i>band</i></dt> 
<dd>May specify a particular band of the source image to be copied, or may be the constant <b>VistaIOAllBands</b> to indicate that all bands of the source image should be copied.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOCopyImagePixels</b> copies pixel values from the source image to the destination image. (No other image properties are copied.)</p>
<p><b>VistaIOCopyImageAttrs</b> copies attributes from the source image to the destination image. (No pixel values are copied.) If the destination image already has an attribute list, it is first deleted. Then the destination image is given a copy of the source image's attribute list. Finally, if the source and destination images do not have the same number of bands then the destination image's band interpretation attributes may be edited to ensure their validity:</p> <ul> <li>if they do not have the same number of bands then (a) any band interpretation attributes, such as <b>frame_interp</b> and <b>color_interp</b>, are deleted from the destination image's copy; (b) the size of the destination image's component dimension (<b>ncomponents</b>) is set equal to its number of bands; and (c) the sizes of its other band interpretation dimensions (<b>nframes</b>, <b>nviewpoints</b>, and <b>ncolors</b>) are set to 1.</li> <li>if they have the same number of bands then (a) all attributes are copied unchanged from the source image to the destination image; and (b) the sizes of the band interpretation dimensions are copied as well.</li>
</ul> <p><b>VistaIOCopyImage</b> copies both pixel values and attributes from one image to the other. It is equivalent to calling both <b>VistaIOCopyImagePixels</b> and <b>VistaIOCopyImageAttrs</b>.</p>
<p>You can specify <small><b>NULL</b></small> as a destination image to any of these routines; they will then create an appropriate destination image, copy to it, and return it. If you supply a destination image to <b>VistaIOCopyImage</b> or <b>VistaIOCopyImagePixels</b>, it must have the same number of rows, number of columns, and pixel representation as the source image; also, it must have a number of bands consistent with <i>src</i> and <i>band</i>.</p> <h2>RETURN VALUES</h2>
<p>Each of these routines returns the destination image if it is successful and <small><b>NULL</b></small> otherwise.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOCopyBand</b>(3), <b>VistaIOCombineBands</b>(3) <b>VistaIOImage</b>(3),</p>
 <h2>NOTES</h2>
<p><b>VistaIOCopyAttrList</b>(3) is used to copy attributes from the source image to the destination image. Thus the destination image's attribute list contains its own copy of each attribute value — except that for a <b>VistaIOPointer</b> value, the pointer is copied but not the (opaque) data structure to which it points.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``Band <i>band</i> referenced in image of <i>nbands</i> band(s).''</dt> 
<dd>The <i>band</i> argument is invalid given the number of bands in <i>src</i>.</dd> 
<dt>``Destination image has <i>dest_nbands</i> bands; <i>src_nbands</i> expected.''</dt> 
<dd>A destination image was specified but it has the wrong number of bands. If <i>band</i> is <b>VistaIOAllBands</b>, the destination image must have the same number of bands as the source image. Otherwise, it must have a single band.</dd> 
<dt>``Destination image has <i>dest_prop</i> <i>property</i>; <i>src_prop</i> expected.''</dt> 
<dd><i>Property</i> is one of ``pixels'', ``rows'', or ``columns''. A destination image was specified but it does not have the same pixel representation, number of rows, and number of columns as the source image.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
