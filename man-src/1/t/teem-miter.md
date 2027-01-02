---
title: "teem-miter(1)"
name: "teem-miter"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teem-miter/"
description: "teem-miter – A simple but effective little volume renderer"
---

<p>teem-miter – A simple but effective little volume renderer</p> <h2>SYNOPSIS</h2>
<p>teem-miter [@file ...] [-i &lt;nsin&gt;] [-vi &lt;nvin&gt;] [-ti &lt;ntin&gt;] \fR</p><p>-txf &lt;nin ...&gt; -fr &lt;eye pos&gt; [-at &lt;at pos&gt;] [-up &lt;up dir&gt;] [-rh] [-or] \</p><p>-dn &lt;near&gt; -di &lt;image&gt; -df &lt;far&gt; [-ar] [-ur &lt;uMin uMax&gt;] [-vr &lt;vMin \</p><dl> 
 
<dd>vMax&gt;] [-fv &lt;field of view&gt;] [-offfr] [-ffr &lt;fake from&gt;] \ [-turn &lt;angle&gt;] [-am &lt;ambient&gt;] [-ld &lt;light pos&gt;] [-is &lt;image size&gt;] \ [-iss &lt;scale&gt;] [-ads &lt;ka kd ks&gt;] [-sp &lt;spec pow&gt;] [-k00 &lt;kernel&gt;] \ [-k11 &lt;kernel&gt;] [-k22 &lt;kernel&gt;] [-ss &lt;shading spec&gt;] [-ns &lt;normal \ spec&gt;] [-side &lt;normal side&gt;] [-rn] [-gmc &lt;min gradmag&gt;] [-step &lt;size&gt;] \ [-ref &lt;size&gt;] [-vp &lt;verbose pixel&gt;] [-n1 &lt;near1&gt;] [-nt &lt;# threads&gt;] \ <b>-o</b> &lt;filename&gt;</dd> 
 
<dd>@file ... = response file(s) containing command-line arguments <b>-i</b> &lt;nsin&gt; = input scalar volume to render (nrrd); default: &quot;&quot;</dd>
</dl><p>-vi &lt;nvin&gt; = input vector volume to render (nrrd); default: ""</p><p>-ti &lt;ntin&gt; = input tensor volume to render (nrrd); default: ""</p><pre><code>-txf &lt;nin ...&gt; = one or more transfer functions (1 or more nrrds)
-fr &lt;eye pos&gt; = camera eye point (3 doubles)</code></pre><p>-at &lt;at pos&gt; = camera look-at point (3 doubles); default: "0 0 0"</p><p>-up &lt;up dir&gt; = camera pseudo-up vector (3 doubles); default: "0 0 1"</p><dl> 
 
<dd><b>-rh</b> = use a right-handed UVN frame (V points down) <b>-or</b> = orthogonal (not perspective) projection</dd>
</dl><pre><code>-dn &lt;near&gt; = distance to near clipping plane (double)
-di &lt;image&gt; = distance to image plane (double)
-df &lt;far&gt; = distance to far clipping plane (double)</code></pre><dl> 
 
<dd><b>-ar</b> = near, image, and far plane distances are relative to the</dd> 
 
<dd>*at* point, instead of the eye point</dd>
</dl><pre><code>-ur &lt;uMin uMax&gt; = range in U direction of image plane (2 doubles)
-vr &lt;vMin vMax&gt; = range in V direction of image plane (2 doubles)</code></pre><p>-fv &lt;field of view&gt; = angle (in degrees) vertically subtended by view window</p><dl> 
 
<dd>(double); default: &quot;20&quot;</dd> 
 
<dd><b>-offfr</b> = the given eye point (&quot;-fr&quot;) is to be interpreted as an</dd> 
 
<dd>offset from the at point.</dd>
</dl><dl> 
<dt><b>-ffr</b> &lt;fake from&gt; = eye point to use for view-dependent transfer functions.</dt> 
<dd>By default (not using this option), the point used is the normally specified camera eye point. (3 doubles)</dd> 
<dt><b>-turn</b> &lt;angle&gt; = angle (degrees) by which to rotate the from point around</dt> 
<dd>true up, for making stereo pairs. Positive means move towards positive U (the right) (double); default: &quot;0.0&quot;</dd>
</dl><p>-am &lt;ambient&gt; = ambient light color (3 floats); default: "1 1 1"</p><dl> 
<dt><b>-ld</b> &lt;light pos&gt; = view space light position (extended to infinity)</dt> 
<dd>(3 floats); default: &quot;0 0 <b>-1</b>&quot;</dd>
</dl><p>-is &lt;image size&gt; = image dimensions (2 ints); default: "256 256"</p><dl> 
<dt><b>-iss</b> &lt;scale&gt; = scaling of image size (from &quot;is&quot;) (float);</dt> 
<dd>default: &quot;1.0&quot;</dd>
</dl><p>-ads &lt;ka kd ks&gt; = phong components (3 floats); default: "0.1 0.6 0.3"</p><p>-sp &lt;spec pow&gt; = phong specular power (double); default: "30"</p><dl> 
<dt><b>-k00</b> &lt;kernel&gt; = value reconstruction kernel (kernel specification);</dt> 
<dd>default: &quot;tent&quot;</dd> 
<dt><b>-k11</b> &lt;kernel&gt; = first derivative kernel (kernel specification);</dt> 
<dd>default: &quot;cubicd:1,0&quot;</dd> 
<dt><b>-k22</b> &lt;kernel&gt; = second derivative kernel (kernel specification);</dt> 
<dd>default: &quot;cubicdd:1,0&quot;</dd> 
<dt><b>-ss</b> &lt;shading spec&gt; = how to do shading (string);</dt> 
<dd>default: &quot;phong:gage(scalar:n)&quot;</dd> 
<dt><b>-ns</b> &lt;normal spec&gt; = &quot;normal&quot; to use for those miteVal's that need one</dt> 
<dd>(string); default: &quot;&quot;</dd>
</dl><h3>-side &lt;normal side&gt; = how to interpret gradients as normals:</h3><dl> 
 
<dd>??o &quot;1&quot;: normal points to lower values (higher == more &quot;inside&quot;) ??o &quot;0&quot;: &quot;two-sided&quot;: dot-products are abs()'d ??o &quot;-1&quot;: normal points to higher values (lower == more &quot;inside&quot;) (int) default: &quot;1&quot;</dd> 
 
<dd><b>-rn</b> = renormalize kernel weights at each new sample location.</dd> 
 
<dd>&quot;Accurate&quot; kernels don't need this; doing it always makes things go slower</dd>
</dl><dl> 
<dt><b>-gmc</b> &lt;min gradmag&gt; = For curvature-based transfer functions, set curvature to</dt> 
<dd>zero when gradient magnitude is below this (double); default: &quot;0.0&quot;</dd> 
<dt><b>-step</b> &lt;size&gt; = step size along ray in world space (double);</dt> 
<dd>default: &quot;0.01&quot;</dd> 
<dt><b>-ref</b> &lt;size&gt; = &quot;reference&quot; step size (world space) for doing opacity</dt> 
<dd>correction in compositing (double); default: &quot;0.01&quot;</dd>
</dl><pre><code>-vp &lt;verbose pixel&gt; = pixel for which to turn on verbose messages (2 ints);</code></pre><dl> 
 
<dd>default: &quot;-1 <b>-1</b>&quot;</dd>
</dl><dl> 
<dt><b>-n1</b> &lt;near1&gt; = opacity close enough to 1.0 to terminate ray (double);</dt> 
<dd>default: &quot;0.99&quot;</dd>
</dl><p>-nt &lt;# threads&gt; = number of threads hoover should use (int); default: "1"</p><pre><code>-o &lt;filename&gt; = file to write output nrrd to (string)</code></pre><h2>SEE ALSO</h2>
<p>The full documentation for <b>teem-miter</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>teem-miter</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info teem-miter</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
