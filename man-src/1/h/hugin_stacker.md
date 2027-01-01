---
title: "hugin_stacker(1)"
name: "hugin_stacker"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hugin_stacker/"
description: "hugin_stacker – stack overlapping images to a single image"
---

<p>hugin_stacker – stack overlapping images to a single image</p> <h2>SYNOPSIS</h2>
<pre><code>hugin_stacker [options] --mode=STRING images</code></pre><h2>DESCRIPTION</h2>
<p><b>hugin_stacker</b> acts on a stack of overlapping images and produces a combined image and/or a set of masked output images.</p>
<p><b>hugin_stacker</b> is useful for e.g.</p>
<ul> <li>automatic tourist removal (not only tourists, also other moving objects ;-))</li> <li>noise reduction</li> <li>visualize movement</li> <li>multiplicity</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>--mode</b></dt> 
<dd>Select stack mode:</dd>
</dl> <dl> 
<dt><b>min|minimum|darkest</b></dt> 
<dd>Select the darkest pixel.</dd> 
<dt><b>max|maximum|brightest</b></dt> 
<dd>Select the brightest pixel.</dd> 
<dt><b>avg|average|mean</b></dt> 
<dd>Calculate the mean for each position.</dd> 
<dt><b>median</b></dt> 
<dd>Calculate the median for each position.</dd> 
<dt><b>winsor</b></dt> 
<dd>Calculate the Winsor trimmed mean for each position. The parameter can be set with <b>--winsor-trim=NUMBER</b> (default: 0.2).</dd> 
<dt><b>sigma</b></dt> 
<dd>Calculate the sigma clipped mean for each position. Fine-tune with <b>--max-sigma=NUMBER</b> (default: 2) and <b>--max-iterations=NUMBER</b> (default: 5).</dd>
</dl>  <h3>Further parameters</h3>
<dl> 
<dt><b>--output=FILE</b></dt> 
<dd>Set the filename for the output file (if not given final.tif is used).</dd> 
<dt><b>--compression=value</b></dt> 
<dd>Set the compression of the output files. For jpeg files use values between 0 and 100. For tiff files valid values are: PACKBITS, DEFLATE, LZW.</dd> 
<dt><b>--bigtiff</b></dt> 
<dd>Write output in BigTIFF format (only with TIFF output).</dd>
</dl> <h3>Mask input images</h3>
<dl> 
<dt><b>--mask-input</b></dt> 
<dd>Beside the stacked output hugin_stacker can also mask the input images (available only for stacking modes median|winsor|clip). This mode is activated with --mask-input. In this case the stacked image is first calculated. Then each pixel in each image is checked: if the value of this pixel differs more then mask sigma * standard deviation from the mean/median, this pixel is made visible. If it is in the mentioned range the pixel is masked out.</dd> 
<dt><b>--mask-sigma=NUMBER</b></dt> 
<dd>sets the sigma parameter for --mask-input. Default is 2.</dd> 
<dt><b>--mask-suffix=STRING</b></dt> 
<dd>Output a separate mask image for each input image named <i>inputfilenameSTRING</i>. Default value is &quot;_mask&quot;.</dd> 
<dt><b>--multi-layer-output</b></dt> 
<dd>Output a layered TIFF with the name specified with <b>--output</b>. The file contains the averaged image as layer 0 and all input images as additional layers with the mask as described above.</dd>
</dl> <h2>AUTHORS</h2>
<p>POD-format documentation converted from &lt;https://wiki.panotools.org/Hugin_stacker&gt; by Andreas Metzler</p>
