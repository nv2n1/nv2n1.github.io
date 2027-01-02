---
title: "dgpart(1)"
name: "dgpart"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dgpart/"
description: "dgmap, dgpart – compute static mappings and partitions in parallel"
---

<p><b>dgmap, dgpart </b>- compute static mappings and partitions in parallel <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>dgmap [options] [gfile] [tfile] [mfile] [lfile]
dgpart [options] [nparts/pwght] [gfile] [mfile] [lfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dgmap</b> program computes, in a parallel way, a static mapping of a source graph onto a target graph.</p>
<p>The <b>dgpart</b> program is a simplified interface to <b>dgmap</b>, which performs graph partitioning instead of static mapping. Consequently, the desired number of parts has to be provided, in lieu of the target architecture. When using the program for graph clustering, the number of parts turns into maximum cluster weight.</p>
<p>The <b>-b</b> and <b>-c</b> option?s allow the user to set preferences on the behavior of the mapping strategy which is used by default. The <b>-m</b> option allows the user to define a custom mapping strategy.</p>
<p>The <b>-q</b> option turns the programs into graph clustering programs. In this case, <b>dgmap</b> only accepts variable-sized target architectures.</p>
<p>Source graph file <i>gfile</i> is either a centralized graph file, or a set of files representing fragments of a distributed graph. For <b>dgmap</b>, the target architecture file <i>tfile</i> describes either algorithmically-coded topologies such as meshes and hypercubes, or decomposition-defined architectures created by means of the <b>amk_grf</b>(1) program. See <b>gmap</b>(1) for a description of target architectures. The resulting mapping is stored in file <i>mfile</i>. Eventual logging information (such as the one produced by option <b>-v</b>) is sent to file <i>lfile</i>. When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitely represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, <b>dgmap</b> and <b>dgpart</b> can directly handle compressed graphs, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.grf.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p>
<p><b>dgmap</b> and <b>dgpart</b> base on implementations of the MPI interface to spread work across the processing elements. They are therefore not likely to be run directly, but instead through some launcher command such as <b>mpirun</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-b</b>?<i>val</i></b></dt> 
<dd>Set maximum load imbalance ratio for graph partitioning or static mapping. When programs are used as clustering tools, this parameter sets the maximum load imbalance ratio for recursive bipartitions. Exclusive with the <b>-m</b> option.</dd> 
<dt><b><b>-c</b>?<i>opt</i></b></dt> 
<dd>Choose default mapping strategy according to one or several option?s among:</dd>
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
</dl>
<p>It is exclusive with the <b>-m</b> option.</p><dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-m</b>?<i>strat</i></b></dt> 
<dd>Use parallel mapping strategy <i>strat</i> (see PT-Scotch user's manual for more information).</dd> 
<dt><b><b>-q</b></b></dt> 
<dd>(for <b>dgpart</b>)</dd> 
<dt><b><b>-q</b>?<i>pwght</i></b></dt> 
<dd>(for <b>dgmap</b>) Use the programs as graph clustering tools instead of static mapping or graph partitioning tools. For <b>dgpart</b>, the number of parts will become the maximum cluster weight. For <b>dgmap</b>, this number <i>pwght</i> has to be passed after the option.</dd> 
<dt><b><b>-r</b>?<i>pnum</i></b></dt> 
<dd>Set root process for centralized files (default is 0).</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd> 
<dt><b><b>-v</b>?<i>verb</i></b></dt> 
<dd>Set verbose mode to <i>verb</i>. It is a set of one of more characters which can be:</dd>
</dl> <dl> 
<dt><b>m</b></dt> 
<dd>mapping information.</dd> 
<dt><b>s</b></dt> 
<dd>strategy information.</dd> 
<dt><b>t</b></dt> 
<dd>timing information.</dd>
</dl> <h2>NOTE</h2>
<p>At the time being (version 5.1), <b>dgmap</b> cannot compute full static mappings as <b>gmap</b>(1) does, but only partitions (that is, mappings onto unweighted or weighted complete graphs). Target architectures other than the 'cmplt' and 'wcmplt' ones will lead to an error message.</p> <h2>EXAMPLES</h2>
<p>Run <b>dgpart</b> on 5 processing elements to compute a partition into 7 parts of graph brol.grf and save the resulting ordering to file brol.map.</p>

<pre>    $ mpirun -np 5 dgpart 7 brol.grf brol.map
</pre><p>Run <b>dgpart</b> on 5 processing elements to partition into 7 parts the distributed graph stored on graph fragment files brol5-0.dgr to brol5-4.dgr, and save the resulting mapping to file brol.map (see <b>dgscat</b>(1) for an explanation of the '%p' and '%r' sequences in names of distributed graph fragments).</p>
<pre>    $ mpirun -np 5 dgpart 7 brol%p-%r.dgr brol.map
</pre> <h2>SEE ALSO</h2>
<p><b>dgtst</b>(1), <b>dgscat</b>(1), <b>amk_grf</b>(1), <b>acpl</b>(1), <b>gmap</b>(1), <b>gmtst</b>(1).</p>
<p>PT-Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
