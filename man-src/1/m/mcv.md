---
title: "mcv(1)"
name: "mcv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcv/"
description: "mcv – mesh file converter"
---

<p><b>mcv </b>- mesh file converter <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mcv [options] [imfile] [omfile] [oxfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mcv</b> program converts Scotch mesh files from and to other external file formats.</p>
<p>File <i>imfile</i> is converted into mesh file <i>omfile</i>, with optional geometry data being put in geometry file <i>oxfile</i>, if it is available.</p>
<p>When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitly represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, <b>mcv</b> can directly handle compressed meshes, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.msh.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-i</b>?<i>ifmt</i></b></dt> 
<dd>Set format of input mesh file, which can be:</dd>
</dl> <dl> 
<dt><b>b?<i>num</i></b></dt> 
<dd>Boeing-Harwell format. This is an elemental matrix format. Only square matrices are supported. In case the file contains several matrices, the <i>num</i> parameter allow the user to provide the index of the matrix to convert, starting from 0. When the <i>num</i> parameter is not set, it is assumed to be 0.</dd> 
<dt><b>s</b></dt> 
<dd>Scotch mesh format.</dd>
</dl> <dl> 
<dt><b><b>-o</b>?<i>ofmt</i></b></dt> 
<dd>Set format of output mesh file, which can be:</dd>
</dl> <dl> 
<dt><b>s</b></dt> 
<dd>Scotch mesh format. This is the only possible choice at the time being.</dd>
</dl> <dl> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Convert a Harwell-Boeing elemental mesh into a Scotch mesh.</p>

<pre>    $ mcv -ib brol.hb brol.msh
</pre> <h2>SEE ALSO</h2>
<p><b>mtst</b>(1), <b>mord</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
