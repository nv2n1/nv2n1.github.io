---
title: "gotst(1)"
name: "gotst"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gotst/"
description: "gomtst – compute statistics on sparse matrix orderings"
---

<p><b>gomtst </b>- compute statistics on sparse matrix orderings <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gotst [options] [gfile] [ofile] [lfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gotst</b> program computes, in a sequential way, statistics on a sparse matrix ordering, such as fill-in, operation count, and separator tree parameters: minimum, maximum, average height and variance of its leaves.</p>
<p>Source graph file <i>gfile</i> can only be a centralized graph file. File <i>ofile</i> represents the ordering of the symmetric sparse matrix the pattern of which is represented by <i>gfile</i>. The resulting statistics are stored in file <i>lfile</i>. When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitly represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, gtst can directly handle compressed graphs, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.grf.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p>
<p>Since <b>gotst</b> performs sequentially the symbolic factorization of matrix <i>gfile</i> in order to compute fill-in and operation count numbers, this program can take a long time or even run out of memory, when applied to very large graphs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Do not account for vertex weights when computing factorization costs.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Display statistics on ordering brol.ord of graph brol.grf:</p>

<pre>    $ gotst brol.grf brol.ord
</pre> <h2>SEE ALSO</h2>
<p><b>gord</b>(1), <b>gtst</b>(1), <b>dgord</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
