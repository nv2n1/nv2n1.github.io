---
title: "dgord(1)"
name: "dgord"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dgord/"
description: "dgord – compute sparse matrix orderings of graphs in parallel"
---

<p><b>dgord </b>- compute sparse matrix orderings of graphs in parallel <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>dgord [options] [gfile] [ofile] [lfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dgord</b> program computes, in a parallel way, an ordering of a Scotch source graph representing the pattern of some symmetric sparse matrix.</p>
<p>Source graph file <i>gfile</i> is either a centralized graph file, or a set of files representing fragments of a distributed graph. The resulting ordering is stored in file <i>ofile</i>. Eventual logging information (such as the one produced by option <b>-v</b>) is sent to file <i>lfile</i>. When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitely represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, <b>dgord</b> can directly handle compressed graphs, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.grf.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p>
<p><b>dgord</b> bases on implementations of the MPI interface to spread work across the processing elements. It is therefore not likely to be run directly, but instead through some launcher command such as <b>mpirun</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-c</b>?opt</b></dt> 
<dd>Choose default ordering strategy according to one or several <i>options</i> among:</dd>
</dl> <dl> 
<dt><b>b</b></dt> 
<dd>enforce load balance as much as possible.</dd> 
<dt><b>q</b></dt> 
<dd>privilege quality over speed (default).</dd> 
<dt><b>s</b></dt> 
<dd>privilege speed over quality.</dd> 
<dt><b>t</b></dt> 
<dd>enforce safety.</dd> 
<dt><b>x</b></dt> 
<dd>enforce scalability.</dd>
</dl> <dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-m</b>?<i>mfile</i></b></dt> 
<dd>Save column block mapping data to file <i>mfile</i>. Mapping data specifies, for each vertex, the index of the column block to which this vertex belongs.</dd> 
<dt><b><b>-o</b>?<i>strat</i></b></dt> 
<dd>Use parallel graph ordering strategy <i>strat</i> (see PT-Scotch user's manual for more information).</dd> 
<dt><b><b>-r</b>?<i>pnum</i></b></dt> 
<dd>Set root process for centralized files (default is 0).</dd> 
<dt><b><b>-t</b>?<i>tfile</i></b></dt> 
<dd>Save partitioning tree data to file <i>tfile</i>. Partitioning tree data specifies, for each vertex, the index of the first vertex of the parent block of the block to which the vertex belongs. Altogether with the mapping data provided in file <i>mfile</i>, it allows one to rebuild the separator tree of the nested dissection process.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd> 
<dt><b><b>-v</b>?<i>verb</i></b></dt> 
<dd>Set verbose mode to <i>verb</i>. It is a set of one of more characters which can be:</dd>
</dl> <dl> 
<dt><b>s</b></dt> 
<dd>strategy information.</dd> 
<dt><b>t</b></dt> 
<dd>timing information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Run <b>dgord</b> on 5 processing elements to reorder matrix graph brol.grf and save the resulting ordering to file brol.ord, using the default sequential graph ordering strategy:</p>

<pre>    $ mpirun -np 5 dgord brol.grf brol.ord
</pre><p>Run <b>dgord</b> on 5 processing elements to reorder the distributed matrix stored on graph fragment files brol5-0.dgr to brol5-4.dgr, and save the resulting ordering to file brol.ord (see <b>dgscat</b>(1) for an explanation of the '%p' and '%r' sequences in names of distributed graph fragments).</p>
<pre>    $ mpirun -np 5 dgord brol%p-%r.dgr brol.ord
</pre> <h2>SEE ALSO</h2>
<p><b>dgtst</b>(1), <b>dgscat</b>(1), <b>gmk_hy</b>(1), <b>gord</b>(1).</p>
<p>PT-Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
