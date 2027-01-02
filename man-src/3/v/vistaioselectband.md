---
title: "VistaIOSelectBand(3)"
name: "vistaioselectband"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioselectband/"
description: "VistaIOSelectBand – select bands of image pixels"
---

<p>VistaIOSelectBand – select bands of image pixels</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOBoolean VistaIOSelectBand (routine, image, band, npixels, first_pixel)
VistaIOStringConst routine;
VistaIOImage image;
VistaIOBand band;
int *npixels;
VistaIOPointer *first_pixel;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>routine</i></dt> 
<dd>Names the routine that is using <b>VistaIOSelectBand</b> to check its arguments. This name is included in any error messages produced by <b>VistaIOSelectBand</b>.</dd> 
<dt><i>image</i></dt> 
<dd>Specifies the image whose pixels are to be selected.</dd> 
<dt><i>band</i></dt> 
<dd>May specify a particular band of the image to be selected, or may be <b>VistaIOAllBands</b> to indicate that all bands of the image should be selected.</dd> 
<dt><i>npixels</i></dt> 
<dd>Returns the number of pixels selected, or may be <small><b>NULL</b></small></dd> 
<dt><i>first_pixel</i></dt> 
<dd>Returns the address of the first pixel selected, or may be <small><b>NULL</b></small></dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOSelectBand</b> selects one or all bands of an image for processing.</p>
<p>The <i>image</i> argument specifies the image, and <i>band</i> specifies either a single band or all bands of that image. <b>VistaIOSelectBand</b> checks the validity of those two arguments, then returns via <i>npixels</i> and <i>first_pixel</i> the number and location of the selected pixels. (The pixels will be occupying a contiguous block of memory.) Either <i>npixels</i> or <i>first_pixel</i> may be <small><b>NULL</b></small> if the corresponding return value is wanted.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOSelectBand</b> returns <small><b>TRUE</b></small> if its <i>image</i> and <i>band</i> arguments are consistent, and <small><b>FALSE</b></small> otherwise.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOImage</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``<i>Routine</i>: Band <i>band</i> referenced in image of <i>nbands</i> band(s).''</dt> 
<dd>The <i>band</i> argument is invalid given the number of bands in <i>image</i>. <i>Routine</i> will be the name supplied by the <i>routine</i> argument.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
