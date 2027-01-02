---
title: "pfsgamma(1)"
name: "pfsgamma"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsgamma/"
description: "pfsgamma – Apply gamma correction to color or gray-scale images"
---

<p>pfsgamma – Apply gamma correction to color or gray-scale images</p> <h2>SYNOPSIS</h2>
<pre><code>pfsgamma [--gamma &lt;gamma&gt; | --inverse-gamma &lt;inv-gamma&gt;] [--mul &lt;multiplier&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to gamma correct a stream of pfs images. Gamma correction is equivalent to raising value of R, G and B (or Y for gray-scale images) channels to 1/gamma power. More information on gamma correction can be found at:</p>
<p>http://www.poynton.com/notes/colour_and_gamma/GammaFAQ.html</p>
<p>This command can work on color images, in which case XYZ channels are transformed to RGB space, then they are gamma corrected before they are converted back to XYZ. For gray-scale images (only Y channel and XZ missing) gamma correction is applied only to Y channel.</p>
<p>Data can be multiplied by an optional multiplier <b>before</b> gamma correction.</p>
<p>Note: gamma correction will set the 'LUMINANCE' tag to 'DISPLAY' thus cancelling any sRGB correction when saving to LDR files (like PPM, TIFF). This will also cause a warning message when saving to HDR files, because the intensities after gamma correction are not linearly related to luminance any more.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--<b>gamma</b> &lt;gamma&gt;, -<b>g</b> &lt;gamma&gt;</dt> 
<dd>Perform gamma correction (input^(1/gamma)). This can be used to convert images from relative luminance or radiance to pixel values. Default value: 1.0</dd> 
<dt>--<b>inverse-gamma</b> &lt;inv-gamma&gt;, -<b>i</b> &lt;inv-gamma&gt;</dt> 
<dd>Perform inverse gamma correction (input^(gamma)). This can be used to convert images from pixel values to relative radiance or luminance.</dd> 
<dt>--<b>mul</b> &lt;mul&gt;, -<b>m</b> &lt;mul&gt;</dt> 
<dd>Multiply data by this value before gamma correction. Default value: 1</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfsgamma -g 1.8 -m 10 | pfsout memorial_gc.ppm</dt> 

<dd>Multiply memorial image by 10, gamma correct it and save to memorial_gc.ppm.</dd></dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsdisplayfunction</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to the pfstools discussion group (http://groups.google.com/group/pfstools).</p>
