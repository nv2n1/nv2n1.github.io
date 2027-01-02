---
title: "amk_ccc(1)"
name: "amk_ccc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amk_ccc/"
description: "amk_ccc, amk_fft2, amk_hy, amk_m2, amk_p2 – create target architectures"
---

<p><b>amk_ccc, amk_fft2, amk_hy, amk_m2, amk_p2 </b>- create target architectures <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>amk_ccc [options] dim [tfile]
amk_fft2 [options] dim [tfile]
amk_hy [options] dim [tfile]
amk_m2 [options] dimX [dimY] [tfile]
amk_p2 [options] [wght0] [wght1] [tfile]</code></pre><h2>DESCRIPTION</h2>
<p>The amk_* programs create target architecture files for some common, regular topologies.</p>
<p><b>amk_ccc</b> creates a decomposition-defined cube-connected-cycle topology of dimension <i>dim</i>. The decomposition is performed first by bisection along the dimensions of the hypercube, then along the remaining cycle graphs.</p>
<p><b>amk_fft2</b> creates a decomposition-defined fast-Fourier-transform topology of dimension <i>dim</i>. The decomposition is performed by recursive bisection of the vertices, by descending dimension (that is, bit number in the labeling of the vertices).</p>
<p><b>amk_hy</b> creates a decomposition-defined hypercube topology of dimension <i>dim</i>. The decomposition is performed by recursive bisection of the vertices, by descending dimension (that is, bit number in the labeling of the vertices). Save for experimentation purposes, this program is deprecated, as the algorithmically-defined 'hcub' target architecture is a more convenient and efficient way to represent hypercube architectures.</p>
<p><b>amk_m2</b> creates a decomposition-defined 2D regular grid topology of dimensions <i>dimX</i> and <i>dimY</i>. The decomposition is performed by recursive splitting along the dimensions, either by cutting the longest one, or by one-way dissection, depending on the '<b>-m</b>' option flag. Save for experimentation purposes, this program is deprecated, as the algorithmically-defined 'mesh2D' and 'mesh3D' target architectures are a more convenient and efficient way to represent 2D and 3D grid architectures.</p>
<p><b>amk_p2</b> creates a weighted path graph topology comprising only two vertices of weights <i>wght0</i> and <i>wght1</i>. This is just a helper program, which builds a 'wcmplt' algorithmically-defined complete graph with two vertices. It may be used to compute weighted bisections of a graph.</p>
<p>When the proper libraries have been included at compile time, the amk_* programs can directly handle compressed files, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.tgt.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-m</b>?<i>meth</i></b></dt> 
<dd>For <b>amk_m2</b> only. Perform either recursive dissection or one-way dissection, according to the given method flag:</dd>
</dl> <dl> 
<dt><b>n</b></dt> 
<dd>perform nested dissection (default).</dd> 
<dt><b>o</b></dt> 
<dd>perform one-way dissection (cut across Y, then X).</dd>
</dl> <dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Create a cube-connected-cycle target architecture of dimension 4, and save it to file 'ccc4.tgt'.</p>

<pre>    $ amk_ccc 4 ccc4.tgt
</pre><p>Run gmap to compute a bisection, into two parts of respective weights 3 and 5, of graph 'brol.grf' and save the resulting mapping to file 'brol.map'. The dash '-' standard file name is used so that the target architecture description is read from the standard input, through the pipe.</p>
<pre>    $ amk_p2 3 5 | gmap brol.grf - brol.map
</pre> <h2>SEE ALSO</h2>
<p><b>acpl</b>(1), <b>atst</b>(1), <b>amk_grf</b>(1), <b>dgmap</b>(1), <b>gmap</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
