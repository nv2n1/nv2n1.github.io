---
title: "teem-mrender(1)"
name: "teem-mrender"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teem-mrender/"
description: "teem-mrender – A demonstration of hoover, gage, and nrrd measures."
---

<p>teem-mrender – A demonstration of hoover, gage, and nrrd measures.</p> <h2>SYNOPSIS</h2>
<p>teem-mrender [@file ...] -i &lt;nin&gt; -k &lt;kind&gt; -fr &lt;eye pos&gt; [-at &lt;at pos&gt;] [-up &lt;up dir&gt;] [-rh] [-or] -dn &lt;near&gt; -di &lt;image&gt; -df &lt;far&gt; [-ar] \ [-ur &lt;uMin uMax&gt;] [-vr &lt;vMin vMax&gt;] [-fv &lt;field of view&gt;] [-offfr] \ [-turn &lt;angle&gt;] [-is &lt;image size&gt;] [-k00 &lt;kernel&gt;] [-k11 &lt;kernel&gt;] \ [-k22 &lt;kernel&gt;] [-rn] -q &lt;query&gt; -m &lt;measure&gt; [-gmc &lt;min gradmag&gt;] \ [-fn &lt;from nan&gt;] [-step &lt;size&gt;] [-nt &lt;# threads&gt;] [-vp &lt;img coords&gt;] \ [-o &lt;filename&gt;]</p><dl> 
 
<dd>@file ... = response file(s) containing command-line arguments</dd> 
 
<dd><b>-i</b> &lt;nin&gt; = input nrrd to render (nrrd)</dd>
</dl><dl> 
<dt><b>-k</b> &lt;kind&gt; = &quot;kind&quot; of volume (&quot;scalar&quot;, &quot;vector&quot;, or &quot;tensor&quot;)</dt> 
<dd>(kind)</dd>
</dl><pre><code>-fr &lt;eye pos&gt; = camera eye point (3 doubles)</code></pre><p>-at &lt;at pos&gt; = camera look-at point (3 doubles); default: "0 0 0"</p><p>-up &lt;up dir&gt; = camera pseudo-up vector (3 doubles); default: "0 0 1"</p><dl> 
 
<dd><b>-rh</b> = use a right-handed UVN frame (V points down) <b>-or</b> = orthogonal (not perspective) projection</dd>
</dl><pre><code>-dn &lt;near&gt; = distance to near clipping plane (double)
-di &lt;image&gt; = distance to image plane (double)
-df &lt;far&gt; = distance to far clipping plane (double)</code></pre><dl> 
 
<dd><b>-ar</b> = near, image, and far plane distances are relative to the</dd> 
 
<dd>*at* point, instead of the eye point</dd>
</dl><dl> 
<dt><b>-ur</b> &lt;uMin uMax&gt; = range in U direction of image plane (2 doubles);</dt> 
<dd>default: &quot;nan nan&quot;</dd> 
<dt><b>-vr</b> &lt;vMin vMax&gt; = range in V direction of image plane (2 doubles);</dt> 
<dd>default: &quot;nan nan&quot;</dd>
</dl><p>-fv &lt;field of view&gt; = angle (in degrees) vertically subtended by view window</p><dl> 
 
<dd>(double); default: &quot;20&quot;</dd> 
 
<dd><b>-offfr</b> = the given eye point (&quot;-fr&quot;) is to be interpreted as an</dd> 
 
<dd>offset from the at point.</dd>
</dl><dl> 
<dt><b>-turn</b> &lt;angle&gt; = angle (degrees) by which to rotate the from point around</dt> 
<dd>true up, for making stereo pairs. Positive means move towards positive U (the right) (double); default: &quot;0.0&quot;</dd>
</dl><p>-is &lt;image size&gt; = image dimensions (2 ints); default: "256 256"</p><dl> 
<dt><b>-k00</b> &lt;kernel&gt; = value reconstruction kernel (kernel specification);</dt> 
<dd>default: &quot;tent&quot;</dd> 
<dt><b>-k11</b> &lt;kernel&gt; = first derivative kernel (kernel specification);</dt> 
<dd>default: &quot;cubicd:1,0&quot;</dd> 
<dt><b>-k22</b> &lt;kernel&gt; = second derivative kernel (kernel specification);</dt> 
<dd>default: &quot;cubicdd:1,0&quot;</dd>
<dd><b>-rn</b> = renormalize kernel weights at each new sample location.</dd> 
 
<dd>&quot;Accurate&quot; kernels don't need this; doing it always makes things go slower</dd></dl><dl> 
<dt><b>-q</b> &lt;query&gt; = the quantity (scalar, vector, or matrix) to learn by</dt> 
<dd>probing (string)</dd> 
<dt><b>-m</b> &lt;measure&gt; = how to collapse list of ray samples into one scalar.</dt> 
<dd>Possibilities include: ??o &quot;min&quot;, &quot;max&quot;, &quot;mean&quot;, &quot;median&quot;, &quot;mode&quot;, &quot;variance&quot;, &quot;skew&quot; (self-explanatory) ??o &quot;intc&quot;, &quot;slope&quot;, &quot;error&quot;: intercept, slope, and error from line fitting ??o &quot;sd&quot;: standard deviation ??o &quot;product&quot;, &quot;sum&quot;: product or sum of all values ??o &quot;L1&quot;, &quot;L2&quot;, &quot;Linf&quot;: different norms ??o &quot;histo-min&quot;, &quot;histo-max&quot;, &quot;histo-mean&quot;, &quot;histo-median&quot;, &quot;histo-mode&quot;, &quot;histo-product&quot;, &quot;histo-l2&quot;, &quot;histo-sum&quot;, &quot;histo-variance&quot;, &quot;histo-sd&quot;: same measures, but for situations where we're given not the original values, but a histogram of them. (measure)</dd> 
<dt><b>-gmc</b> &lt;min gradmag&gt; = For curvature-related queries, set answer to zero when</dt> 
<dd>gradient magnitude is below this (double); default: &quot;0.0&quot;</dd> 
<dt><b>-fn</b> &lt;from nan&gt; = When histo-based measures generate NaN answers, the</dt> 
<dd>value that should be substituted for NaN. (double); default: &quot;nan&quot;</dd> 
<dt><b>-step</b> &lt;size&gt; = step size along ray in world space (double);</dt> 
<dd>default: &quot;0.01&quot;</dd>
</dl><p>-nt &lt;# threads&gt; = number of threads hoover should use (int); default: "1"</p><dl> 
<dt><b>-vp</b> &lt;img coords&gt; = pixel coordinates for which to turn on all verbose</dt> 
<dd>debugging messages, or &quot;-1 <b>-1</b>&quot; to disable this. (2 ints); default: &quot;-1 <b>-1</b>&quot;</dd> 
<dt><b>-o</b> &lt;filename&gt; = file to write output nrrd to. Defaults to stdout (&quot;-&quot;).</dt> 
<dd>(string); default: &quot;-&quot;</dd>
</dl><h2>DESCRIPTION</h2>
<p>Uses hoover to cast rays through a volume (scalar, vector, or tensor), gage to measure one of various quantities along the rays, and a specified nrrd measure to reduce all the values along a ray down to one scalar, which is saved in the output (double) image.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>teem-mrender</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>teem-mrender</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info teem-mrender</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
