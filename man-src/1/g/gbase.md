---
title: "gbase(1)"
name: "gbase"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbase/"
description: "gbase – sets the base value of a source graph"
---

<p><b>gbase </b>- sets the base value of a source graph <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gbase [options] bval [igfile] [ogfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gbase</b> program allows one to set to <i>bval</i> the base value of a source graph, that is, the starting index used to number its vertices and edges. The base value can be set to 0 or 1, so that graphs can be easily imported from and/or exported to tools written in C or Fortran. Scotch can handle graphs irrespective of their base value.</p>
<p>When the proper libraries have been included at compile time, <b>gbase</b> can directly handle compressed graphs, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.grf.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Set the base of graph 'brol.grf' to 1, and write the modified graph to file 'brol_b1.grf'.</p>

<pre>    $ gbase 1 brol.grf brol_b1.grf
</pre> <h2>SEE ALSO</h2>
<p><b>gcv</b>(1), <b>gmk_hy</b>(1), <b>gmk_msh</b>(1), <b>gtst</b>(1), <b>gmap</b>(1), <b>gord</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
