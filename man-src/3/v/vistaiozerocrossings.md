---
title: "VistaIOZeroCrossings(3)"
name: "vistaiozerocrossings"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiozerocrossings/"
description: "VistaIOZeroCrossings – mark zero crossings in an image"
---

<p>VistaIOZeroCrossings – mark zero crossings in an image</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOImage VistaIOZeroCrossings (src, dest, band)
VistaIOImage src, dest;
VistaIOBand band;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>Specifies the source image in which zero crossings are to be located.</dd> 
<dt><i>dest</i></dt> 
<dd>May specify a destination image to contain the results, or <small><b>NULL</b></small> to indicate that a new destination image should be created.</dd> 
<dt><i>band</i></dt> 
<dd>May specify a particular band of the source image to be processed, or may be the constant <b>VistaIOAllBands</b> to indicate that all bands of the source image should be processed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOZeroCrossings</b> marks the zero crossings of an image. It examines pixels of the source image, <i>src</i>, and sets destination pixels according to whether they correspond to zero crossings. If a destination pixel does not lie on a zero crossing, it is set to zero. If it does, it is set to the gradient of the zero crossing. The gradient is simply computed as the magnitude of the difference between pixels on each side of the zero crossing.</p>
<p>If the <i>dest</i> argument is <small><b>NULL</b></small>, <b>VistaIOZeroCrossings</b> creates a destination image with the appropriate properties. Otherwise, <i>dest</i> specifies an existing destination image to be used.</p>
<p>The destination image is smaller than the source image by one row and one column. It has either the same number of bands as the source image (if <i>band</i> is <b>VistaIOAllBands</b>), or a single band (if <i>band</i> specifies a particular band). Its pixel representation depends on that of the source image as defined by the following table:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;">Source Representation</td> <td style="text-align: center;">Destination Representation</td> </tr> <tr> <td style="text-align: center;"><b>VistaIOBit</b></td> <td style="text-align: center;"><i>not supported</i></td> </tr> <tr> <td style="text-align: center;"><b>VistaIOUByte</b></td> <td style="text-align: center;"><i>not supported</i></td> </tr> <tr> <td style="text-align: center;"><b>VistaIOSByte</b></td> <td style="text-align: center;"><b>VistaIOUByte</b></td> </tr> <tr> <td style="text-align: center;"><b>VistaIOShort</b></td> <td style="text-align: center;"><b>VistaIOLong</b></td> </tr> <tr> <td style="text-align: center;"><b>VistaIOLong</b></td> <td style="text-align: center;"><b>VistaIOLong</b></td> </tr> <tr> <td style="text-align: center;"><b>VistaIOFloat</b></td> <td style="text-align: center;"><b>VistaIOFloat</b></td> </tr> <tr> <td style="text-align: center;"><b>VistaIODouble</b></td> <td style="text-align: center;"><b>VistaIODouble</b></td> </tr>
</table> <h2>RETURN VALUES</h2>
<p><b>VistaIOZeroCrossings</b> returns the destination image if successful and <small><b>NULL</b></small> otherwise.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOCanny</b>(3), <b>VistaIOLinkImage</b>(3), <b>VistaIOImage</b>(3),</p>
 <h2>NOTES</h2>
<p><b>VistaIOZeroCrossings</b> labels the destination image as a gradient image by giving it the attributes <b>ncomponents: 1</b> and <b>component_interp: gradient</b>.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``Band <i>band</i> referenced in image of <i>nbands</i> band(s).''</dt> 
<dd>The <i>band</i> argument is invalid given the number of bands in <i>src</i>.</dd> 
<dt>``Source image has unsigned pixels.''</dt> 
<dd>How can an image of unsigned pixels have zero crossings? Such source images are not supported.</dd> 
<dt>``Destination image has <i>dest_nbands</i> bands; <i>src_nbands</i> expected.''</dt> 
<dd>A destination image was specified but it has the wrong number of bands. If <i>band</i> is <b>VistaIOAllBands</b>, the destination image must have the same number of bands as the source image. Otherwise, it must have a single band.</dd> 
<dt>``Destination image has <i>dest_prop</i> <i>property</i>; <i>src_prop</i> expected.''</dt> 
<dd><i>Property</i> is one of ``pixels'', ``rows'', or ``columns''. A destination image was specified but it does not have the same pixel representation, number of rows, and number of columns as the source image.</dd>
</dl> <h2>AUTHORS</h2>
<p>David Lowe &lt;lowe@cs.ubc.ca&gt;, Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
