---
title: "teem-vprobe(1)"
name: "teem-vprobe"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teem-vprobe/"
description: "teem-vprobe – Shows off the functionality of the gage library."
---

<p>teem-vprobe – Shows off the functionality of the gage library.</p> <h2>SYNOPSIS</h2>
<pre><code>teem-vprobe -i &lt;nin&gt; -k &lt;kind&gt; [-v &lt;verbosity&gt;] -q &lt;query&gt; [-s &lt;sclX \fR</code></pre><h2>DESCRIPTION</h2>
<p>Uses gageProbe() to query various kinds of volumes to learn various measured or derived quantities. Can set environment variable TEEM_VPROBE_HACK_ZI to limit probing to a single z slice.</p>
<dl> 
 
<dd>sclY sxlZ&gt;] [-k00 &lt;kern00&gt;] [-k11 &lt;kern11&gt;] [-k22 &lt;kern22&gt;] [-seed &lt;N&gt;] \ [-ssn &lt;SS #&gt;] [-ssr &lt;scale range&gt;] [-sss &lt;scale save path&gt;] [-ssw &lt;SS \ pos&gt;] [-kssblur &lt;kernel&gt;] [-kss &lt;kernel&gt;] [-ssrn &lt;ssrn&gt;] [-ssu] [-rn] \ [-gmc &lt;min gradmag&gt;] [-t &lt;type&gt;] [-o &lt;nout&gt;]</dd> 
 
<dd><b>-i</b> &lt;nin&gt; = input volume</dd> 
 
<dd><b>-k</b> &lt;kind&gt; = &quot;kind&quot; of volume (&quot;scalar&quot;, &quot;vector&quot;, &quot;tensor&quot;, or</dd> 
 
<dd>&quot;dwi&quot;)</dd>
</dl>
<p><b>-v</b> &lt;verbosity&gt; = verbosity level (int); default: &quot;1&quot;</p>
<dl> 
 
<dd><b>-q</b> &lt;query&gt; = the quantity (scalar, vector, or matrix) to learn by</dd> 
 
<dd>probing (string)</dd>
</dl>
<dl> 
<dt><b>-s</b> &lt;sclX sclY sxlZ&gt; = scaling factor for resampling on each axis (&gt;1.0 :</dt> 
<dd>supersampling) (3 doubles); default: &quot;1.0 1.0 1.0&quot;</dd>
</dl>
<p><b>-k00</b> &lt;kern00&gt; = kernel for gageKernel00; default: &quot;tent&quot;</p>
<p><b>-k11</b> &lt;kern11&gt; = kernel for gageKernel11; default: &quot;cubicd:1,0&quot;</p>
<p><b>-k22</b> &lt;kern22&gt; = kernel for gageKernel22; default: &quot;cubicdd:1,0&quot;</p>
<dl> 
 
<dd><b>-seed</b> &lt;N&gt; = RNG seed; mostly for debugging (unsigned int);</dd> 
 
<dd>default: &quot;42&quot;</dd> 
 
<dd><b>-ssn</b> &lt;SS #&gt; = how many scale-space samples to evaluate, or, 0 to</dd> 
 
<dd>turn-off all scale-space behavior (unsigned int); default: &quot;0&quot;</dd>
</dl>
<dl> 
<dt><b>-ssr</b> &lt;scale range&gt; = range of scales in scale-space (2 doubles);</dt> 
<dd>default: &quot;nan nan&quot;</dd>
</dl>
<p><b>-sss</b> &lt;scale save path&gt; = give a non-empty path string (like &quot;./&quot;) to save out</p>
<dl> 
 
<dd>the pre-blurred volumes computed for the stack (string); default: &quot;&quot;</dd>
</dl>
<dl> 
<dt><b>-ssw</b> &lt;SS pos&gt; = &quot;world&quot;-space position (true sigma) at which to</dt> 
<dd>sample in scale-space (double); default: &quot;0&quot;</dd> 
<dt><b>-kssblur</b> &lt;kernel&gt; = blurring kernel, to sample scale space;</dt> 
<dd>default: &quot;dgauss:1,5&quot;</dd> 
<dt><b>-kss</b> &lt;kernel&gt; = kernel for reconstructing from scale space samples;</dt> 
<dd>default: &quot;tent&quot;</dd> 
<dt><b>-ssrn</b> &lt;ssrn&gt; = enable derivative normalization based on scale space</dt> 
<dd>(int); default: &quot;0&quot;</dd>
<dd><b>-ssu</b> = do uniform samples along sigma, and not (by default)</dd> 
 
<dd>samples according to the logarithm of diffusion time</dd> 
 
<dd><b>-rn</b> = renormalize kernel weights at each new sample</dd> 
 
<dd>location. &quot;Accurate&quot; kernels don't need this; doing it always makes things go slower</dd></dl>
<dl> 
<dt><b>-gmc</b> &lt;min gradmag&gt; = For curvature-based queries, use zero when gradient</dt> 
<dd>magnitude is below this (double); default: &quot;0.0&quot;</dd>
<dd><b>-t</b> &lt;type&gt; = type of output volume (type); default: &quot;float&quot; <b>-o</b> &lt;nout&gt; = output volume (string); default: &quot;-&quot;</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>teem-vprobe</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>teem-vprobe</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info teem-vprobe</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
