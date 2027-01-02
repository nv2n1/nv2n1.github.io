---
title: "mtst(1)"
name: "mtst"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtst/"
description: "mtst – test the consistency of source meshes"
---

<p><b>mtst </b>- test the consistency of source meshes <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mtst [options] [mfile] [lfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mtst</b> program checks, in a sequential way, the consistency of a Scotch source mesh and, in case of success, outputs some statistics regarding edge weights, node and element vertex weights, and node and element vertex degrees.</p>
<p>Source mesh file <i>mfile</i> can only be a centralized mesh file. The resulting statistics are stored in file <i>lfile</i>. When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitly represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, <b>mtst</b> can directly handle compressed meshes, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.msh.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Test the consistency of mesh brol.msh:</p>

<pre>    $ mtst brol.msh
</pre> <h2>SEE ALSO</h2>
<p><b>mcv</b>(1), <b>mord</b>(1), <b>gmk_msh</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
