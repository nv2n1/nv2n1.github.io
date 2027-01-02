---
title: "teem-ilk(1)"
name: "teem-ilk"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teem-ilk/"
description: "teem-ilk – (I)mage (L)inear Trans(X-->K)forms."
---

<p>teem-ilk – (I)mage (L)inear Trans(X--&gt;K)forms.</p> <h2>SYNOPSIS</h2>
<pre><code>teem-ilk [@file ...] [-i &lt;image&gt;] [-0 &lt;origin&gt;] \fR</code></pre><h2>DESCRIPTION</h2>
<p>/usr/bin/teem-ilk: (I)mage (L)inear Trans(X--&gt;K)forms. Applies linear (homogenous coordinate) transforms to a given image, using the given kernel for resampling.</p>
<p><b>-t</b> &lt;xform0 ...&gt; [-k &lt;kernel&gt;] [-min &lt;xMin yMin&gt;] [-max &lt;xMax yMax&gt;] \</p>
<dl> 
 
<dd>[-b &lt;boundary&gt;] [-bg &lt;bg0 bg1 ...&gt;] [-s &lt;xSize ySize&gt;] [-a &lt;avg #&gt;] \ [-o &lt;filename&gt;]</dd> 
 
<dd>@file ... = response file(s) containing command-line arguments</dd>
</dl>
<p><b>-i</b> &lt;image&gt; = input image; default: &quot;-&quot;</p>
<dl> 
<dt><b>-0</b> &lt;origin&gt; = where to location (0,0) prior to applying transforms.</dt> 
<dd>??o &quot;u:&lt;float&gt;,&lt;float&gt;&quot; locate origin in a unit box [0,1]x[0,1] which covers the original image ??o &quot;p:&lt;float&gt;,&lt;float&gt;&quot; locate origin at a particular pixel location, in the index space of the image default: &quot;p:0,0&quot;</dd> 
<dt><b>-t</b> &lt;xform0 ...&gt; = transform(s) to apply to image. Transforms are applied in</dt> 
<dd>the order in which they appear. ??o &quot;identity&quot;: no geometric transform, just resampling ??o &quot;translate:x,y&quot;: shift image by vector (x,y), as measured in pixels ??o &quot;rotate:ang&quot;: rotate CCW by ang degrees ??o &quot;scale:xs,ys&quot;: scale by xs in X, and ys in Y ??o &quot;shear:fix,amnt&quot;: shear by amnt, keeping fixed the pixels along a direction &lt;fix&gt; degrees from the X axis ??o &quot;flip:ang&quot;: flip along axis an angle &lt;ang&gt; degrees from the X axis ??o &quot;a,b,tx,c,d,ty&quot;: specify the transform explicitly in row-major order (opposite of PostScript) (1 or more 2D transforms)</dd>
</dl>
<p><b>-k</b> &lt;kernel&gt; = reconstruction kernel; default: &quot;cubic:0,0.5&quot;</p>
<dl> 
<dt><b>-min</b> &lt;xMin yMin&gt; = lower bounding corner of output image. Default (by not</dt> 
<dd>using this option) is the lower corner of input image. (2 doubles)</dd> 
<dt><b>-max</b> &lt;xMax yMax&gt; = upper bounding corner of output image. Default (by not</dt> 
<dd>using this option) is the upper corner of input image. (2 doubles)</dd> 
<dt><b>-b</b> &lt;boundary&gt; = what to do when sampling outside original image.</dt> 
<dd>??o &quot;bleed&quot;: copy values at image border outward ??o &quot;wrap&quot;: do wrap-around on image locations ??o &quot;pad&quot;: use a given background value (via &quot;-bg&quot;) default: &quot;bleed&quot;</dd>
</dl>
<p><b>-bg</b> &lt;bg0 bg1 ...&gt; = background color to use with boundary behavior &quot;pad&quot;.</p>
<dl> 
 
<dd>Defaults to all zeroes. (1 or more floats)</dd>
</dl>
<dl> 
<dt><b>-s</b> &lt;xSize ySize&gt; = For each axis, information about how many samples in</dt> 
<dd>output: ??o &quot;x&lt;float&gt;&quot;: number of output samples is some scaling of the number input of samples; multiplied by &lt;float&gt; ??o &quot;&lt;int&gt;&quot;: specify exact number of samples (2 sampling specifications) default: &quot;x1 x1&quot;</dd> 
<dt><b>-a</b> &lt;avg #&gt; = number of averages (if there there is only one rotation)</dt> 
<dd>(unsigned int); default: &quot;0&quot;</dd>
</dl>
<p><b>-o</b> &lt;filename&gt; = file to write output nrrd to (string); default: &quot;-&quot;</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Teem</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Teem</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Teem</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
