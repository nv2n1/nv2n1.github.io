---
title: "gmtst(1)"
name: "gmtst"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmtst/"
description: "gmtst – compute statistics on mappings"
---

<p><b>gmtst </b>- compute statistics on mappings <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gmtst [options] [gfile] [tfile] [mfile] [lfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gmtst</b> program computes, in a sequential way, statistics on a static mapping, such as load imbalance ratio, edge dilation distribution, etc. It yields the same results as the ones produced by the <b>-vm</b> option of the <b>gmap</b>(1) program.</p>
<p>Source graph file <i>gfile</i> can only be a centralized graph file. File <i>tfile</i> represents the target architecture onto which <i>gfile</i> was mapped. If mapping file <i>mfile</i> was produced by <b>gpart</b>(1), the target architecture file to provide <b>gmtst</b> should describe a complete graph with the same number of vertices as the requested number of parts, for instance by means of the '<b>cmplt</b> <i>num</i>' algorithmically-described architecture. The resulting statistics are stored in file <i>lfile</i>. When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitly represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, gtst can directly handle compressed graphs, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.grf.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display statistics on mapping brol.map of graph brol.grf onto target architecture brol.tgt:</p>

<pre>    $ gmtst brol.grf brol.tgt brol.map
</pre><p>Display statistics on partitioning brol.map of graph brol.grf into <i>num</i> parts. Note the use of the complete graph algorithmically-described architecture and of the shell pipe command to provide the complete target architecture description on the standard input of the <b>gmtst</b> command:</p>
<pre>    $ echo &quot;cmplt num&quot; | gmtst brol.grf - brol.map
</pre> <h2>SEE ALSO</h2>
<p><b>gmap</b>(1), <b>gout</b>(1), <b>gtst</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
