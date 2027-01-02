---
title: "teem-gprobe(1)"
name: "teem-gprobe"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teem-gprobe/"
description: "Teem-gprobe – Shows off the functionality of the gage library"
---

<p>Teem-gprobe – Shows off the functionality of the gage library</p> <h2>SYNOPSIS</h2>
<pre><code>teem-gprobe -i &lt;nin&gt; -k &lt;kind&gt; [-v &lt;verbosity&gt;] -q &lt;query&gt; \fR</code></pre><h2>DESCRIPTION</h2>
<p>./teem-gprobe: Shows off the functionality of the gage library. Uses gageProbe() to query various kinds of volumes to learn various measured or derived quantities.</p>
<dl> 
 
<dd>[-gmc &lt;min gradmag&gt;] [-ofs] [-seed &lt;N&gt;] [-k00 &lt;kern00&gt;] [-k11 &lt;kern11&gt;] \ [-k22 &lt;kern22&gt;] [-rn] [-ssn &lt;SS #&gt;] [-ssr &lt;scale range&gt;] \ [-kssb &lt;kernel&gt;] [-kssr &lt;kernel&gt;] [-ssu] [-sso] [-ssnd] [-ssf &lt;SS \ read/save format&gt;] [-s &lt;sclX sclY sxlZ&gt;] [-ssp &lt;pos&gt;] [-pg &lt;nrrd&gt;] \ [-pi &lt;nrrd&gt;] [-pp &lt;pos ...&gt;] [-eps &lt;epsilon&gt;] [-psi &lt;p&gt;] [-t &lt;type&gt;] \ [-o &lt;nout&gt;]</dd> 
 
<dd><b>-i</b> &lt;nin&gt; = input volume</dd> 
 
<dd><b>-k</b> &lt;kind&gt; = &quot;kind&quot; of volume (&quot;scalar&quot;, &quot;vector&quot;, &quot;tensor&quot;,</dd> 
 
<dd>or &quot;dwi&quot;)</dd> 
 
<dd><b>-v</b> &lt;verbosity&gt; = verbosity level (int); default: &quot;1&quot;</dd> 
 
<dd><b>-q</b> &lt;query&gt; = the quantity (scalar, vector, or matrix) to learn</dd> 
 
<dd>by probing (string)</dd>
</dl>
<dl> 
<dt><b>-gmc</b> &lt;min gradmag&gt; = For curvature-based queries, use zero when</dt> 
<dd>gradient magnitude is below this (double); default: &quot;0.0&quot;</dd>
<dd><b>-ofs</b> = If only per-axis spacing is available, use that</dd> 
 
<dd>to contrive full orientation info</dd> 
 
<dd><b>-seed</b> &lt;N&gt; = RNG seed; mostly for debugging (unsigned int);</dd> 
 
<dd>default: &quot;42&quot;</dd> 
 
<dd><b>-k00</b> &lt;kern00&gt; = kernel for gageKernel00; default: &quot;tent&quot; <b>-k11</b> &lt;kern11&gt; = kernel for gageKernel11; default: &quot;cubicd:1,0&quot; <b>-k22</b> &lt;kern22&gt; = kernel for gageKernel22; default: &quot;cubicdd:1,0&quot;</dd> 
 
<dd><b>-rn</b> = renormalize kernel weights at each new sample</dd> 
 
<dd>location. &quot;Accurate&quot; kernels don't need this; doing it always makes things go slower</dd> 
 
<dd><b>-ssn</b> &lt;SS #&gt; = how many scale-space samples to evaluate, or, 0</dd> 
 
<dd>to turn-off all scale-space behavior (unsigned int); default: &quot;0&quot;</dd></dl>
<dl> 
<dt><b>-ssr</b> &lt;scale range&gt; = range of scales in scale-space (2 doubles);</dt> 
<dd>default: &quot;nan nan&quot;</dd>
<dd><b>-kssb</b> &lt;kernel&gt; = blurring kernel, to sample scale space;</dd> 
 
<dd>default: &quot;dgauss:1,5&quot;</dd> 
 
<dd><b>-kssr</b> &lt;kernel&gt; = kernel for reconstructing from scale space</dd> 
 
<dd>samples; default: &quot;hermite&quot;</dd> 
 
<dd><b>-ssu</b> = do uniform samples along sigma, and not (by</dd> 
 
<dd>default) samples according to the effective diffusion scale</dd> 
 
<dd><b>-sso</b> = if not using &quot;-ssu&quot;, use pre-computed optimal</dd> 
 
<dd>sigmas when possible</dd> 
 
<dd><b>-ssnd</b> = normalize derivatives by scale</dd></dl>
<p><b>-ssf</b> &lt;SS read/save format&gt; = printf-style format (including a &quot;%u&quot;) for the</p>
<dl> 
 
<dd>filenames from which to read pre-blurred volumes computed for the stack, if they exist and match the stack parameters, and where to save them if they had to be re-computed. Leave this as empty string to disable this. (string); default: &quot;&quot;</dd>
</dl>
<dl> 
<dt><b>-s</b> &lt;sclX sclY sxlZ&gt; = scaling factor for resampling on each axis (&gt;1.0</dt> 
<dd>: supersampling); use &quot;-ssp&quot; (and &quot;-psi&quot;)to specify scale position of sampling (3 doubles); default: &quot;1 1 1&quot;</dd>
<dd><b>-ssp</b> &lt;pos&gt; = when using scale-space, scale-position at which</dd> 
 
<dd>to probe (double); default: &quot;0&quot;</dd> 
 
<dd><b>-pg</b> &lt;nrrd&gt; = overrides &quot;-s&quot;: 2-D nrrd which specifies origin</dd> 
 
<dd>and direction vectors for sampling grid; default: &quot;&quot;</dd> 
 
<dd><b>-pi</b> &lt;nrrd&gt; = overrides &quot;-pv&quot;: probes at this list of 3-vec or</dd> 
 
<dd>4-vec positions; default: &quot;&quot;</dd> 
 
<dd><b>-pp</b> &lt;pos ...&gt; = overrides &quot;-pi&quot;: only sample at this specified</dd> 
 
<dd>point (3..4 doubles); default: &quot;nan nan nan&quot;</dd> 
 
<dd><b>-eps</b> &lt;epsilon&gt; = if non-zero, and if query is a scalar, and if</dd> 
 
<dd>using &quot;pp&quot; to query at a single point, then do epsilon offset probes to calculate discrete differences, to find the numerical gradient and hessian (for debugging) (double); default: &quot;0&quot;</dd> 
 
<dd><b>-psi</b> &lt;p&gt; = whether the probe location specification (by any</dd> 
 
<dd>of the four previous flags) are in index space (bool); default: &quot;true&quot;</dd> 
 
<dd><b>-t</b> &lt;type&gt; = type of output volume (type); default: &quot;float&quot; <b>-o</b> &lt;nout&gt; = output volume (string); default: &quot;-&quot;</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Teem</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Teem</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Teem</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
