---
title: "fitrans(1)"
name: "fitrans"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fitrans/"
description: "fitrans – performing spatial transformations on the input image"
---

<p>fitrans – performing spatial transformations on the input image</p> <h2>SYNOPSIS</h2>
<pre><code>fitrans [transformation and options] &lt;input&gt; [-o|--output &lt;output&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of this program is to perform specific or generic geometric transformations on the input image.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Gives some version information about the program.</dd> 
<dt><b>-i</b>, <b>--input</b> &lt;image file&gt;</dt> 
<dd>Name of the input FITS image file.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;image file&gt;</dt> 
<dd>Name of the output FITS image file.</dd> 
<dt><b>-b</b>, <b>--bitpix</b> &lt;bitpix&gt;</dt> 
<dd>Standard FITS output bitpix value.</dd> 
<dt><b>-D</b>, <b>--data</b> &lt;spec&gt;</dt> 
<dd>Output pixel data format specification.</dd>
</dl> <h3>Spatial transformations:</h3>
<dl> 
<dt><b>-T</b>, <b>--input-transformation</b> &lt;transformation file&gt;</dt> 
<dd>Name of the file which contains the transformation description.Such a file can be created e.g. by the programs `grtrans` or `grmatch`. This file contains basically the same set of &lt;keyword&gt; = &lt;value&gt; pairs as it is used after the <b>-t</b>|--transformation option (see there).</dd> 
<dt><b>-t</b>, <b>--transformation</b> &lt;transformation&gt;</dt> 
<dd>Comma-separated list of parameters for the spatial transformation, see section &quot;Parameters for spatial transformations&quot; below.</dd> 
<dt><b>-e</b>, <b>--shift</b> &lt;dx&gt;,&lt;dy&gt;</dt> 
<dd>Imply a transformation that shifts the image by &lt;dx&gt;,&lt;dy&gt;.</dd> 
<dt><b>--reverse</b>, <b>--inverse</b></dt> 
<dd>Apply the inverse transformation to the image rather than the original one.</dd> 
<dt><b>-m</b></dt> 
<dd>Simple linear interpolation between pixels, with no exact flux conservation (just a multiplication by the Jacobian of the transformation).</dd> 
<dt><b>-l</b></dt> 
<dd>Linear interpolation between the pixels involving exact flux conservation by integrating on the image surface.</dd> 
<dt><b>-c</b></dt> 
<dd>Bicubic spline interpolation between pixels, with no exact flux conservation (just a multiplication by the Jacobian of the transformation).</dd> 
<dt><b>-k</b></dt> 
<dd>Interpolation by integrationg the flux on a biquadratic interpolation surface, yielding exact flux conservation.</dd> 
<dt><b>-s</b>, <b>--size</b> &lt;sx&gt;,&lt;sy&gt;</dt> 
<dd>The size of the output image if it should differ from the original image size.</dd> 
<dt><b>-f</b>, <b>--offset</b> &lt;x&gt;,&lt;y&gt;</dt> 
<dd>Zero-point coordinate of the output image in the input image.</dd>
</dl> <h3>Parameters for spatial transformations:</h3>
<dl> 
<dt>type=&lt;type&gt;</dt> 
<dd>Type of the transformation. In the actual implementation, the only supported type for a transformation is &quot;polynomial&quot;.</dd> 
<dt>order=&lt;order&gt;</dt> 
<dd>Polynomial order for the transformation.</dd> 
<dt>dxfit=&lt;coefficients&gt;</dt> 
<dd>Comma-separated list of the polynomial coefficients for the X coordinate. The number of coefficients must be 1, 3, 6, ... for the orders 0, 1, 2, ... respectively.</dd> 
<dt>dyfit=&lt;coefficients&gt;</dt> 
<dd>Comma-separated list of the polynomial coefficients for the Y coordinate.</dd>
</dl> <h3>Other simple spatial geometric transformations:</h3>
<dl> 
<dt><b>-z</b>, <b>--zoom</b> &lt;factor&gt;, <b>--zoom-xy</b> &lt;x&gt;,&lt;y&gt;</dt> 
<dd>Zoom the image by the given (integer) factor, involving a biquadratic subpixel-level interpolation and therefore exact flux conservation.</dd> 
<dt><b>-r</b>, <b>--shrink</b> &lt;factor&gt;, <b>--shrink-xy</b> &lt;x&gt;,&lt;y&gt;</dt> 
<dd>Shrink the image by the given (integer) factor(s).</dd> 
<dt><b>-d</b>, <b>--median</b></dt> 
<dd>Use a median-based averaging during the shrinking operation.</dd> 
<dt><b>-v</b>, <b>--truncated-mean</b> &lt;Nr&gt;</dt> 
<dd>Compute a truncated mean during the shrinking operation by rejecting the &lt;Nr&gt; number of lower and upper points.</dd> 
<dt><b>--optimistic-masking</b></dt> 
<dd>Imply some optimism during the shrinking operation: masked pixels are ignored during the averaging process and the final mask will be computed in a complement manner.</dd> 
<dt><b>-g</b>, <b>--magnify</b> &lt;factor&gt;, <b>--magnify-xy</b> &lt;x&gt;,&lt;y&gt;</dt> 
<dd>Same as zooming the image but there is no subpixel-level interpolation.</dd>
</dl> <h3>Large-scale image smoothing:</h3>
<dl> 
<dt><b>-a</b>, <b>--smooth</b> &lt;parameters&gt;</dt> 
<dd>Perform a smoothing on the image. The parameters of the smoothing are the following:</dd> 
<dt>spline</dt> 
<dd>Do a spline interpolation smoothing</dd> 
<dt>polynomial</dt> 
<dd>Do a polynomial interpolation smoothing</dd> 
<dt>[xy]order=&lt;order&gt;</dt> 
<dd>Spatial order of the smoothing function. The order in the X and Y coordinates can be set independently, by setting &quot;xorder=...&quot; or &quot;yorder=...&quot;.</dd> 
<dt>unity</dt> 
<dd>Scale the resulting smoothed image to have a mean of 1.</dd> 
<dt>detrend</dt> 
<dd>The resulting image will be the original image divided by the best fit smoothed surface.</dd> 
<dt>[xy]hsize=&lt;halfsize&gt;</dt> 
<dd>Do a box filtering with the given halfsize.</dd> 
<dt>mean</dt> 
<dd>Use the mean value of the pixels for the box filtering.</dd> 
<dt>median</dt> 
<dd>Use the median value of the pixels for the box filtering.</dd> 
<dt>iterations=&lt;iterations&gt;</dt> 
<dd>Number of iterations to reject outlier pixels from the box.</dd> 
<dt>lower, upper, sigma=&lt;sigma&gt;</dt> 
<dd>Lower, upper or symmetric rejection level in the units of standard deviation.</dd>
</dl> <h3>Noise estimation:</h3>
<dl> 
<dt><b>-n</b>, <b>--noise</b></dt> 
<dd>Derive an image which reflects the &quot;noise level&quot; of the image.</dd>
</dl> <h3>Slicing or exploding data cube images:</h3>
<dl> 
<dt><b>-y</b>, <b>--layer</b> &lt;layer&gt;</dt> 
<dd>Layer (z-axis index) of the desired image slice.</dd> 
<dt><b>-x</b>, <b>--explode</b> &lt;basename&gt;</dt> 
<dd>Explode the input image into individual planar (two dimensional) FITS image. The basename must contain at least one printf-like tag of %d, %i, %o, %x or %X that is replaced by the appropriate layer number index.</dd> 
<dt><b>-y</b>, <b>--first-layer</b> &lt;n&gt;</dt> 
<dd>Use the specified value for the first layer index. The subsequent layer indices are incremented normally. By default, the index of the first data cube layer is 0.</dd>
</dl> <h3>Multiple stamp extraction:</h3>
<dl> 
<dt><b>-c</b>, <b>--cut</b> &lt;basename&gt;</dt> 
<dd>Extract stamps with a size defined by the <b>-s</b>|--size argument. The stamps are extracted on a grid, defined by the <b>-p</b>|--step and <b>-w</b>|--count arguments where the stamp grid offset is defined by the <b>-f</b>|--offset argument. The &lt;basename&gt; should contain two spefic printf-like elements of %x and %y which are replaced by the corresponding stamp indices in the X and Y directions. In order to have some sort of pretty-printing in the file names, the %x and %y parts may have the form of %.&lt;N&gt;x and %.&lt;N&gt;y. Note that despite of the %x convention, both %x and %y are printed in decimal system.</dd> 
<dt><b>-w</b>, <b>--count</b> &lt;count_x&gt;,&lt;count_y&gt;</dt> 
<dd>Number of stamps to be extracted in X and Y directions, respectively.</dd> 
<dt><b>-s</b>, <b>--size</b> &lt;sx&gt;,&lt;sy&gt;</dt> 
<dd>The size of the output image stamps.</dd> 
<dt><b>-p</b>, <b>--step</b> &lt;step_x&gt;,&lt;step_y&gt;</dt> 
<dd>Step size between the stamps in the units of pixels and in the X and Y directions, respectively. Note that if &lt;step_x&gt; is smaller than &lt;sx&gt; (or similarly, if &lt;step_y&gt; is smaller than &lt;sy&gt;), then the output stamps will overlap. This might also be intentional for various applications.</dd> 
<dt><b>-f</b>, <b>--offset</b> &lt;x&gt;,&lt;y&gt;</dt> 
<dd>Zero-point coordinate of the lower-left pixel of the lower-left output stamp (having an index of %x=0 and %y=0) in the frame of the input image.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
