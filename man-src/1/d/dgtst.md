---
title: "dgtst(1)"
name: "dgtst"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dgtst/"
description: "dgtst – test the consistency of source graphs in parallel"
---

<p><b>dgtst </b>- test the consistency of source graphs in parallel <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>dgtst [options] [gfile] [lfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dgtst</b> program checks, in a parallel way, the consistency of a Scotch source graph and, in case of success, outputs some statistics regarding edge weights, vertex weights, and vertex degrees.</p>
<p>It produces the very same results as the <b>gtst</b>(1) program of the Scotch sequential distribution, but unlike this latter it can handle distributed graphs.</p>
<p>Source graph file <i>gfile</i> is either a centralized graph file, or a set of files representing fragments of a distributed graph. The resulting statistics are stored in file <i>lfile</i>. When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitly represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, <b>dgtst</b> can directly handle compressed graphs, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.grf.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p>
<p><b>dgtst</b> bases on implementations of the MPI interface to spread work across the processing elements. It is therefore not likely to be run directly, but instead through some launcher command such as <b>mpirun</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-r</b>?<i>pnum</i></b></dt> 
<dd>Set root process for centralized files (default is 0).</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Run <b>dgtst</b> on 5 processing elements to test the consistency of graph brol.grf</p>

<pre>    $ mpirun -np 5 dgtst brol.grf
</pre><p>Run dgord on 5 processing elements to test the consistency of a distributed graph stored on graph fragment files brol5-0.dgr to brol5-4.dgr, and save the resulting ordering to file brol.ord (see <b>dgscat</b>(1) for an explanation of the '%p' and '%r' sequences in names of distributed graph fragments).</p>
<pre>    $ mpirun -np 5 dgtst brol%p-%r.dgr brol.ord
</pre> <h2>SEE ALSO</h2>
<p><b>dgscat</b>(1), <b>gtst</b>(1), <b>dgord</b>(1).</p>
<p>PT-Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
