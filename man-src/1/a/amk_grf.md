---
title: "amk_grf(1)"
name: "amk_grf"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amk_grf/"
description: "amk_grf – create target architecture from source graph"
---

<p><b>amk_grf </b>- create target architecture from source graph <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>amk_grf [options] [gfile] [tfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>amk_grf</b> program builds a decomposition-defined target architecture <i>tfile</i> from a source graph <i>gfile</i>.</p>
<p>Target architectures define the topology of the target graphs used by static mapping programs <b>gmap</b>(1) and <b>dgmap</b>(1). Target architectures can be either algorithmically-defined, for common, regular topologies, or decomposition-defined, such as the ones produced by <b>amk_grf</b>.</p>
<p>When the proper libraries have been included at compile time, <b>amk_grf</b> can directly handle compressed files, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.tgt.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p>
<p>Since decomposition-defined target architecture files have a size which is quadratic in the number of target vertices, because of the presence of a distance matrix structure, using compressed files to store them may save a lot of space.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-2</b></b></dt> 
<dd>Create a 'deco 2' instead of a 'deco 1' architecture.</dd> 
<dt><b><b>-b</b>?<i>strat</i></b></dt> 
<dd>Apply bipartitioning strategy <i>strat</i> to compute the recursive bipartition of the whole source graph into smaller target subdomains.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-l</b>?<i>lfile</i></b></dt> 
<dd>Only keep vertices the indices of which belong to the space-separated list stored in <i>lfile</i>. This allows one to create target architectures which can even be disjoint subsets of a larger target architecture, modeled as a graph.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Create a decomposition-defined target architecture from a 2D regular grid source graph of dimension 3 times 5, and save it, as a compiled target architecture, under the <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) format, to file 'm3x5.tgt.gz'.</p>

<pre>    $ gmk_m2 3 5 | amk_grf | acpl - m3x5.tgt.gz
</pre><p>Note that, in this precise case, it would be much preferable to use directly the 'mesh2D' algorithmically-defined target architecture.</p>
<pre>    $ echo &quot;mesh2D 3 5&quot; &gt; m3x5.tgt
</pre> <h2>SEE ALSO</h2>
<p><b>acpl</b>(1), <b>amk_ccc</b>(1), <b>atst</b>(1), <b>dgmap</b>(1), <b>gmap</b>(1), <b>gmtst</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
