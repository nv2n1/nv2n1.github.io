---
title: "VistaIOCopyBand(3)"
name: "vistaiocopyband"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiocopyband/"
description: "VistaIOCopyBand – copy image pixel values"
---

<p>VistaIOCopyBand – copy image pixel values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOBoolean VistaIOCopyBand (src, src_band, dest, dest_band)
VistaIOImage src, dest;
VistaIOBand src_band, dest_band;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>Specifies the image to copy from (the source image).</dd> 
<dt><i>src_band</i></dt> 
<dd>May specify a particular band of the source image to copy from, or may be <b>VistaIOAllBands</b> to indicate that all bands of the source image should be copied.</dd> 
<dt><i>dest</i></dt> 
<dd>Specifies the image to copy to (the destination image).</dd> 
<dt><i>dest_band</i></dt> 
<dd>Specifies the first band of the destination image to receive pixel values from the source image.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOCopyBand</b> copies pixel values from a source image, <i>src</i>, to a destination image, <i>dest</i>. The two images must have the same pixel representation, number of rows, and number of columns.</p>
<p>If <i>src_band</i> is the constant <b>VistaIOAllBands</b>, all of the source image's bands of pixel values are copied to the destination image beginning at the destination band <i>dest_band</i>. The destination image must have at least <i>dest_band</i> + <b>VistaIOImageNBands</b> (<i>src</i>) - 1 bands.</p>
<p>Otherwise, <i>src_band</i> specifies a single band of the source image. That band is copied to a single band, <i>dest_band</i>, of the destination image. The destination image must have at least <i>dest_band</i> + 1 bands.</p>
<p>Unlike most Vista image processing routines, this one does not copy the source image's attributes to the destination image.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOCopyImage</b> returns <small><b>TRUE</b></small> if it is successful and <small><b>FALSE</b></small> otherwise.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOCopyImage</b>(3), <b>VistaIOCombineBands</b>(3), <b>VistaIOImage</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``No destination specified.''</dt> 
<dd>The destination image, <i>dest</i> must be supplied.</dd> 
<dt>``Band <i>band</i> referenced in image of <i>nbands</i> band(s).''</dt> 
<dd>The <i>src_band</i> (<i>dest_band</i>) argument is outside the range of source (destination) image band numbers.</dd> 
<dt>``Destination image has <i>dest_nbands</i> bands; <i>nbands</i> expected.''</dt> 
<dd>The destination image has too few bands.</dd> 
<dt>``Destination image has <i>dest_prop</i> <i>property</i>; <i>src_prop</i> expected.''</dt> 
<dd><i>Property</i> is one of ``pixels'', ``rows'', or ``columns''. The destination image does not have the same pixel representation, number of rows, and number of columns as the source image.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
