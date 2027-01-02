---
title: "mord(1)"
name: "mord"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mord/"
description: "mord – compute sparse matrix orderings of meshes"
---

<p><b>mord </b>- compute sparse matrix orderings of meshes <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mord [options] [mfile] [ofile] [lfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mord</b> program computes, in a sequential way, an ordering of a Scotch source mesh representing the pattern of some symmetric sparse matrix. Only nodes of the mesh are effectively ordered. Elements provide connectivity information, such that every node is considered to be linked to all of the nodes which share at least an element with it.</p>
<p>Source mesh file <i>mfile</i> can only be a centralized mesh file. The resulting ordering is stored in file <i>ofile</i>. Eventual logging information (such as the one produced by option <b>-v</b>) is sent to file <i>lfile</i>. When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitely represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, gord can directly handle compressed meshes, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.msh.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p> <h2>OPTIONS</h2>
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
</dl> <dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-m</b>?<i>mfile</i></b></dt> 
<dd>Save column block mapping data to file <i>mfile</i>. Mapping data specifies, for each node vertex, the index of the column block to which this node vertex belongs.</dd> 
<dt><b><b>-o</b>?<i>strat</i></b></dt> 
<dd>Use sequential mesh ordering strategy <i>strat</i> (see Scotch user's manual for more information).</dd> 
<dt><b><b>-t</b>?<i>tfile</i></b></dt> 
<dd>Save partitioning tree data to file <i>tfile</i>. Partitioning tree data specifies, for each node vertex, the index of the first node vertex of the parent block of the block to which the node vertex belongs. Altogether with the mapping data provided in file <i>mfile</i>, it allows one to rebuild the separator tree of the nested dissection process.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd> 
<dt><b><b>-v</b>?<i>verb</i></b></dt> 
<dd>Set verbose mode to <i>verb</i>. It is a set of one of more characters which can be:</dd>
</dl> <dl> 
<dt><b>s</b></dt> 
<dd>strategy information.</dd> 
<dt><b>t</b></dt> 
<dd>timing information.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Reorder matrix mesh brol.msh and save the resulting ordering to file brol.ord using the default sequential mesh ordering strategy:</p>

<pre>    $ mord brol.msh brol.ord
</pre> <h2>SEE ALSO</h2>
<p><b>gmk_msh</b>(1), <b>gotst</b>(1), <b>mtst</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
