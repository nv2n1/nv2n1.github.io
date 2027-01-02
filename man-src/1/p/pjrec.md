---
title: "pjrec(1)"
name: "pjrec"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pjrec/"
description: "pjrec – reconstruction from projections"
---

<p>pjrec – reconstruction from projections</p> <h2>SYNOPSIS</h2>
<pre><code>pjrec projection-file image-file nx-image ny-image [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><i>pjrec</i> takes projection data from <i>raysum-fileP and produces an</i> <i>(IF) image file </i><i>image-file</i><i>, of size </i><i>nx-image</i><i> by</i> <i></i><i>ny-image</i><i> pixels, containing the reconstructed image.</i></p> <h2>OPTIONS</h2>
<p><i>pjrec</i> accepts the following options, which control the reconstruction algorithm:</p>
<dl> 
<dt><b>--interp</b></dt> 
<dd>Interpolation method during backprojection</dd>
</dl> <dl> 
<dt><b>nearest</b></dt> 
<dd>Nearest neighbor interpolation</dd> 
<dt><b>linear</b></dt> 
<dd>Linear interpolation</dd>
</dl> <dl> 
<dt><b>--preinterpolate</b></dt> 
<dd>Preinterpolation factor (default = 1). Used only with frequency-based filtering</dd> 
<dt><b>--filter</b></dt> 
<dd>Filter name</dd>
</dl> <dl> 
<dt><b>abs_bandlimit</b></dt> 
<dd>Abs * Bandlimiting (default)</dd> 
<dt><b>abs_sinc</b></dt> 
<dd>Abs * Sinc</dd> 
<dt><b>abs_cosine</b></dt> 
<dd>Abs * Cosine</dd> 
<dt><b>abs_hamming</b></dt> 
<dd>Abs * Hamming</dd> 
<dt><b>shepp</b></dt> 
<dd>Shepp-Logan</dd> 
<dt><b>bandlimit</b></dt> 
<dd>Bandlimiting</dd> 
<dt><b>sinc</b></dt> 
<dd>Sinc</dd> 
<dt><b>cosine</b></dt> 
<dd>Cosine</dd> 
<dt><b>triangle</b></dt> 
<dd>Triangle</dd> 
<dt><b>hamming</b></dt> 
<dd>Hamming</dd>
</dl> <dl> 
<dt><b>--filter-method</b></dt> 
<dd>Filter method before backprojections</dd>
</dl> <dl> 
<dt><b>convolution</b></dt> 
<dd>Spatial filtering (default)</dd> 
<dt><b>fourier</b></dt> 
<dd>Frequency filtering with discete fourier</dd> 
<dt><b>fourier_table</b></dt> 
<dd>Frequency filtering with table lookup fourier</dd> 
<dt><b>fft</b></dt> 
<dd>Fast Fourier Transform</dd>
</dl> <dl> 
<dt><b>--zeropad n</b></dt> 
<dd>Set zeropad level (default = 0). set n to number of powers to two to pad</dd> 
<dt><b>--filter-generation</b></dt> 
<dd>Filter Generation mode</dd>
</dl> <dl> 
<dt><b>direct</b></dt> 
<dd>Use direct filter in spatial or frequency domain (default)</dd> 
<dt><b>inverse_fourier</b></dt> 
<dd>Use inverse fourier transform of inverse filter</dd>
</dl> <dl> 
<dt><b>--backproj</b></dt> 
<dd>Backprojection Method</dd>
</dl> <dl> 
<dt><b>trig</b></dt> 
<dd>Trigometric functions at every point</dd> 
<dt><b>table</b></dt> 
<dd>Trigometric functions with precalculated table</dd> 
<dt><b>diff</b></dt> 
<dd>Difference method</dd> 
<dt><b>diff2</b></dt> 
<dd>Optimized difference method (default)</dd> 
<dt><b>idiff2</b></dt> 
<dd>Optimized difference method with integer math</dd> 
<dt><b>idiff3</b></dt> 
<dd>Highly-optimized difference method with integer math</dd>
</dl> <dl> 
<dt><b>--filter-param</b></dt> 
<dd>Alpha level for Hamming filter</dd> 
<dt><b>--trace</b></dt> 
<dd>Set tracing to level:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>No tracing (default)</dd> 
<dt><b>console</b></dt> 
<dd>Text level tracing</dd>
</dl> <dl> 
<dt><b>--verbose Turn on verbose mode</b></dt> 
 
<dt><b>--debug Turn on debug mode</b></dt> 
 
<dt><b>--version Print version</b></dt> 
 
<dt><b>--help Print a terse help message</b></dt> 

</dl> <h2>AUTHORS</h2>
<p>Kevin Rosenberg, M.D. &lt;kevin@ctsim.org&gt;</p> <h2>HISTORY</h2>
<p>CTSim was begun in 1983 using MS-DOS and an EGA display adapter. In 1999 it was ported to GNU/Linux and later ported to Microsoft Windows.</p> <h2>SEE ALSO</h2>
<p><b>ctsim</b>(1) <b>ctsimtext</b>(1) <b>if1</b>(1) <b>if2</b>(1) <b>ifinfo</b>(1) <b>linogram</b>(1) <b>phm2helix</b>(1) <b>phm2if</b>(1) <b>phm2pj</b>(1) <b>pj2if</b>(1) <b>pjHinterp</b>(1) <b>pjinfo</b>(1)</p>
