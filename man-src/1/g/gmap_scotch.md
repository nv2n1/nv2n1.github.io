---
title: "gmap_scotch(1)"
name: "gmap_scotch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmap_scotch/"
description: "gmap, gpart – compute static mappings and partitions sequentially"
---

<p><b>gmap, gpart </b>- compute static mappings and partitions sequentially <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gmap [options] [gfile] [tfile] [mfile] [lfile]
gpart [options] [nparts/pwght] [gfile] [mfile] [lfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gmap</b> program computes, in a sequential way, a static mapping of a source graph onto a target graph.</p>
<p>The <b>gpart</b> program is a simplified interface to <b>gmap</b>, which performs graph partitioning instead of static mapping. Consequently, the desired number of parts has to be provided, in lieu of the target architecture. When using the program for graph clustering, the number of parts turns into maximum cluster weight.</p>
<p>The <b>-b</b> and <b>-c</b> option?s allow the user to set preferences on the behavior of the mapping strategy which is used by default. The <b>-m</b> option allows the user to define a custom mapping strategy.</p>
<p>The <b>-q</b> option turns the programs into graph clustering programs. In this case, <b>gmap</b> only accepts variable-sized target architectures.</p>
<p>Source graph file <i>gfile</i> can only be a centralized graph file. For <b>gmap</b>, the target architecture file <i>tfile</i> describes either algorithmically-coded topologies such as meshes and hypercubes, or decomposition-defined architectures created by means of the <b>amk_grf</b>(1) program. The resulting mapping is stored in file <i>mfile</i>. Eventual logging information (such as the one produced by option <b>-v</b>) is sent to file <i>lfile</i>. When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitely represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, <b>gmap</b> and <b>gpart</b> can directly handle compressed graphs, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.grf.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p> <h2>OPTIONS</h2>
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
</dl>
<p>It is exclusive with the <b>-m</b> option.</p> <dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-m</b>?<i>strat</i></b></dt> 
<dd>Use sequential mapping strategy <i>strat</i> (see Scotch user's manual for more information).</dd> 
<dt><b><b>-q</b></b></dt> 
<dd>(for <b>gpart</b>)</dd> 
<dt><b><b>-q</b>?<i>pwght</i></b></dt> 
<dd>(for <b>gmap</b>) Use the programs as graph clustering tools instead of static mapping or graph partitioning tools. For <b>gpart</b>, the number of parts will become the maximum cluster weight. For <b>gmap</b>, this number <i>pwght</i> has to be passed after the option.</dd> 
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
</dl> <h2>TARGET ARCHITECTURES</h2>
<p>Target architectures represent graphs onto which source graphs are mapped. In order to speed-up the obtainment of target architecture topological properties during the computation of mappings, some classical topologies are algorithmically coded into the mapper itself. These topologies are consequently simply defined by their code name, followed by their dimensional parameters:</p>
<dl> 
<dt><b>cmplt <i>dim</i></b></dt> 
<dd>unweighted complete graph of size <i>dim</i>.</dd> 
<dt><b>cmpltw <i>dim</i> <i>w0</i> <i>w1</i> ... <i>wdim-1</i></b></dt> 
<dd>weighted complete graph of size size and of respective loads <i>w0</i>, <i>w1</i>, ..., <i>wdim-1</i>.</dd> 
<dt><b>hcub <i>dim</i></b></dt> 
<dd>hypercube of dimension <i>dim</i>.</dd> 
<dt><b>leaf <i>hgt</i> <i>n0</i> <i>w0</i> ... <i>nhgt-1</i> <i>whgt-1</i></b></dt> 
<dd>tree-leaf graph of height <i>hgt</i> with (<i>n0</i> times <i>n1</i> times ... <i>nhgt-1</i>) vertices, with inter-cluster link weights of <i>w0</i>, <i>w1</i>, ... <i>whgt-1</i>.</dd> 
<dt><b>mesh2D <i>dimX</i> <i>dimY</i></b></dt> 
<dd>2D mesh of <i>dimX</i> times <i>dimY</i> nodes.</dd> 
<dt><b>mesh3D <i>dimX</i> <i>dimY</i> <i>dimZ</i></b></dt> 
<dd>23 mesh of <i>dimX</i> times <i>dimY</i> times <i>dimZ</i> nodes.</dd> 
<dt><b>torus2D <i>dimX</i> <i>dimY</i></b></dt> 
<dd>2D torus of <i>dimX</i> times <i>dimY</i> nodes.</dd> 
<dt><b>torus3D <i>dimX</i> <i>dimY</i> <i>dimZ</i></b></dt> 
<dd>3D torus of <i>dimX</i> times <i>dimY</i> times <i>dimZ</i> nodes.</dd>
</dl>
<p>Other target topologies can be created from their source graph description by using the <b>amk_grf</b>(1) command. In this case, the target description will begin with the code name <b>deco</b>.</p> <h2>MAPPINGS</h2>
<p>Mappings are represented by as many lines as there are vertices in the source graph. Each of these lines is made of two figures: the number of the vertex (or its label if source graph vertices are labeled) and the index of the target vertex to which it has been assigned. Target vertex indices range from 0 to the number of vertices in the target architecture (that is, the number of parts) minus one.</p>
<p>This block of lines is always preceded by the number of such lines. In most cases, since full mappings are requested, the number of lines is equal to the number of vertices in the source graph.</p> <h2>EXAMPLES</h2>
<p>Run <b>gpart</b> to compute a partition into 7 parts of graph 'brol.grf' and save the resulting ordering to file 'brol.map'.</p>

<pre>    $ gpart 7 brol.grf brol.map
</pre><p>Run <b>gmap</b> to compute a partition, into 3 parts of respective weights 1, 2 and 4, of graph 'brol.grf' and save the resulting mapping to file 'brol.map'. The dash '-' standard file name is used so that the target architecture description is read from the standard input, through the pipe, as provided by the 'echo' shell command.</p>
<pre>    $ echo &quot;cmpltw 3 1 2 4&quot; | gmap brol.grf - brol.map
</pre> <h2>SEE ALSO</h2>
<p><b>amk_grf</b>(1), <b>acpl</b>(1), <b>gmtst</b>(1), <b>dgmap</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
