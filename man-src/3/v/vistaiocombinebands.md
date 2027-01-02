---
title: "VistaIOCombineBands(3)"
name: "vistaiocombinebands"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiocombinebands/"
description: "VistaIOCombineBands, VistaIOCombineBandsVa – copy a series of image bands"
---

<p>VistaIOCombineBands, VistaIOCombineBandsVa – copy a series of image bands</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOImage VistaIOCombineBands (nels, src_images, src_bands, dest)
int nels;
VistaIOImage src_images[], dest;
VistaIOBand src_bands[];
VistaIOImage VistaIOCombineBandsVa (dest, src_image1, src_band1, ..., NULL)
VistaIOImage dest, src_image1;
VistaIOBand src_band1;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>nels</i></dt> 
<dd>Specifies the number of elements in the <i>src_images</i> and <i>src_bands</i> arrays.</dd> 
<dt><i>src_images</i></dt> 
<dd>Specifies an array of images containing the bands to be copied (i.e., the source images).</dd> 
<dt><i>src_bands</i></dt> 
<dd>Specifies an array identifying the bands to be copied. Each element may specify a particular band of the corresponding source image, or it may be the constant <b>VistaIOAllBands</b> to indicate that all bands of the corresponding source image should be copied.</dd> 
<dt><i>dest</i></dt> 
<dd>May specify an image to copy to (i.e., the destination image), or may be <small><b>NULL</b></small> to indicate that a new destination image should be created.</dd> 
<dt><i>src_image1</i></dt> 
<dd>Specifies the first image containing a band or bands to be copied (i.e., the first source image).</dd> 
<dt><i>src_band1</i></dt> 
<dd>May specify a particular band of <i>src_image1</i> to be copied, or it may be the constant <b>VistaIOAllBands</b> to indicate that all bands of <i>src_image1</i> should be copied.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOCombineBands</b> copies bands of pixel values from various source images to a destination image. The source images are listed in the array <i>src_images</i>, and the band(s) to be copied from each is listed in the array <i>src_bands</i>. Both arrays must have <i>nels</i> elements. A <i>src_bands</i> element may be <b>VistaIOAllBands</b>, indicating that all bands of the corresponding source image are to be copied, or it may be a particular band number, indicating that only that band of the corresponding source image is to be copied.</p>
<p><b>VistaIOCombineBandsVa</b> is similar except that the source images and band numbers are specified by a variable-length argument list. The argument list contains one or more pairs of the form <i>src_image1</i>, <i>src_band1</i>, and it is terminated by the value <small><b>NULL</b></small></p>
<p>All source images must have have the same pixel representation, number of rows, and number of columns.</p>
<p>If <i>dest</i> is <small><b>NULL</b></small>, a destination image is created with the same pixel representation, number of rows, and number of columns as the source images. The image is created with a number of bands equal to the total number of bands to be copied.</p>
<p>Otherwise <i>dest</i> specifies an image to which pixel values are to be copied. It must have the same pixel representation, number of rows, and number of columns as the source image, and it must have a number of bands equal to the total number bands to be copied.</p>
<p>Source image bands, taken in the sequence specified, are copied to consecutive destination image bands.</p> <h2>RETURN VALUES</h2>
<p>Both routines return the destination image if they are successful and <small><b>NULL</b></small> otherwise.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOCopyBand</b>(3), <b>VistaIOCopyImage</b>(3), <b>VistaIOImage</b>(3),</p>
 <h2>NOTES</h2>
<p>No attributes are copied from any source images to the destination image.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``Band <i>band</i> referenced in image of <i>nbands</i> band(s).''</dt> 
<dd>Band <i>band</i> is to be copied from a source image having <i>nbands</i> bands. However <i>band</i> is outside of the range [0, <i>nbands</i> - 1].</dd> 
<dt>``Destination image has <i>dest_nbands</i> bands; <i>src_nbands</i> expected.''</dt> 
<dd>A destination image was specified but it has the wrong number of bands.</dd> 
<dt>``Destination image has <i>dest_prop</i> <i>property</i>; <i>src_prop</i> expected.''</dt> 
<dd><i>Property</i> is one of ``pixels'', ``rows'', or ``columns''. A destination image was specified but it does not have the same pixel representation, number of rows, and number of columns as the source images.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
