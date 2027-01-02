---
title: "gcv(1)"
name: "gcv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcv/"
description: "gcv – graph file converter"
---

<p><b>gcv </b>- graph file converter <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gcv [options] [igfile] [ogfile] [oxfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gcv</b> program converts Scotch graph files from and to other external file formats.</p>
<p>File <i>igfile</i> is converted into graph file <i>ogfile</i>, with optional geometry data being put in geometry file <i>oxfile</i>, if it is available.</p>
<p>When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitly represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, <b>gcv</b> can directly handle compressed graphs, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.grf.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-i</b>?<i>ifmt</i></b></dt> 
<dd>Set format of input graph file, which can be:</dd>
</dl> <dl> 
<dt><b>b?<i>num</i></b></dt> 
<dd>Boeing-Harwell format. This is a matrix format. Only square matrices are supported. Square matrices with unsymmetric pattern are symmetrized. In case the file contains several matrices, the <i>num</i> parameter allow the user to provide the index of the matrix to convert, starting from 0. When the <i>num</i> parameter is not set, it is assumed to be 0.</dd> 
<dt><b>c</b></dt> 
<dd>Chaco format. This is an adjacency graph format, also used by MeTiS.</dd> 
<dt><b>m</b></dt> 
<dd>Matrix Market format. This is a matrix format describing individual edges. Matrix pattern is symmetrized, such that rectangular matrices are eventually squared.</dd> 
<dt><b>s</b></dt> 
<dd>Scotch graph format. This is an adjacency graph format.</dd>
</dl> <dl> 
<dt><b><b>-o</b>?<i>ofmt</i></b></dt> 
<dd>Set format of output graph file, which can be:</dd>
</dl> <dl> 
<dt><b>c</b></dt> 
<dd>Chaco format.</dd> 
<dt><b>m</b></dt> 
<dd>Matrix Market symmetric pattern format.</dd> 
<dt><b>s</b></dt> 
<dd>Scotch format. This is the default.</dd>
</dl> <dl> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Convert a Matrix Market graph into a Scotch graph. Matrix Market files do not comprise geometry data, so no geometry file is needed on output:</p>

<pre>    $ gcv -im brol.mm brol.grf
</pre> <h2>SEE ALSO</h2>
<p><b>gbase</b>(1), <b>gtst</b>(1), <b>gmap</b>(1), <b>gord</b>(1), <b>gout</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
