---
title: "gtst(1)"
name: "gtst"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtst/"
description: "gtst – test the consistency of source graphs"
---

<p><b>gtst </b>- test the consistency of source graphs <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gtst [options] [gfile] [lfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gtst</b> program checks, in a sequential way, the consistency of a Scotch source graph and, in case of success, outputs some statistics regarding edge weights, vertex weights, and vertex degrees.</p>
<p>It produces the very same results as the <b>dgtst</b>(1) program of the PT-Scotch parallel distribution, but unlike this latter it cannot handle distributed graphs.</p>
<p>Source graph file <i>gfile</i> can only be a centralized graph file. The resulting statistics are stored in file <i>lfile</i>. When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitly represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, <b>gtst</b> can directly handle compressed graphs, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.grf.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Test the consistency of graph brol.grf:</p>

<pre>    $ gtst brol.grf
</pre> <h2>SEE ALSO</h2>
<p><b>dgtst</b>(1), <b>gbase</b>(1), <b>gmap</b>(1), <b>gord</b>(1), <b>gout</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
