---
title: "teem-overrgb(1)"
name: "teem-overrgb"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teem-overrgb/"
description: "teem-overrgb – Composites an RGBA nrrd over a background color."
---

<p>teem-overrgb – Composites an RGBA nrrd over a background color.</p> <h2>SYNOPSIS</h2>
<pre><code>teem-overrgb -i &lt;nin&gt; [-c &lt;contrast&gt;] [-cfp &lt;fixed point&gt;] \fR</code></pre><h2>DESCRIPTION</h2>
<p>./teem-overrgb: Composites an RGBA nrrd over a background color (or image), after doing gamma correction, then quantizes to an 8-bit image. Actually, the input nrrd can have more than 4 values per pixel, but only the first four are used. If the RGBA nrrd is floating point, the values are taken at face value; if it is fixed point, the values interpreted as having been quantized (so that 8-bit RGBA images will act as you expect). When compositing with a background image, the given background image does not have to be the same size as the input image; it will be resampled (with linear interpolation) to fit.</p>
<dl> 
 
<dd>[-g &lt;gamma&gt;] [-b &lt;background&gt;] [-bi &lt;nbg&gt;] <b>-o</b> &lt;filename&gt;</dd>
</dl>
<p><b>-i</b> &lt;nin&gt; = input nrrd to composite (nrrd)</p>
<dl> 
<dt><b>-c</b> &lt;contrast&gt; = contrast to apply to RGB values, before gamma. &quot;0.0&quot;</dt> 
<dd>means no change, &quot;1.0&quot; means thresholding, &quot;-1.0&quot; means a complete washout. (double); default: &quot;0.0&quot;</dd>
</dl>
<p><b>-cfp</b> &lt;fixed point&gt; = component level that doesn't change with contrast</p>
<dl> 
 
<dd>(double); default: &quot;0.5&quot;</dd>
</dl>
<dl> 
<dt><b>-g</b> &lt;gamma&gt; = gamma to apply to image data, after contrast (double);</dt> 
<dd>default: &quot;1.0&quot;</dd> 
<dt><b>-b</b> &lt;background&gt; = background color to composite against; white is 1 1 1,</dt> 
<dd>not 255 255 255. (3 doubles); default: &quot;0 0 0&quot;</dd> 
<dt><b>-bi</b> &lt;nbg&gt; = 8-bit RGB background image to composite against (nrrd);</dt> 
<dd>default: &quot;&quot;</dd>
</dl>
<p><b>-o</b> &lt;filename&gt; = file to write output PPM image to (string)</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>teem-overrgb</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>teem-overrgb</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info teem-overrgb</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
