---
title: "atst(1)"
name: "atst"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atst/"
description: "atst – test the consistency of target architectures"
---

<p><b>atst </b>- test the consistency of target architectures <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>atst [options] [afile] [lfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>atst</b> program checks the consistency of a Scotch decomposition-defined target architecture and, in case of success, outputs some statistics regarding the number of target vertices and the length of paths linking them. Target architectures define the topology of the target graphs used by static mapping programs <b>gmap</b>(1) and <b>dgmap</b>(1).</p>
<p>The resulting statistics are stored in file <i>lfile</i>. When file names are not specified, data is read from standard input and written to standard output. Standard streams can also be explicitly represented by a dash '-'.</p>
<p>When the proper libraries have been included at compile time, <b>atst</b> can directly handle compressed files, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.tgt.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Test the consistency of architecture arch.tgt:</p>

<pre>    $ atst arch.tgt
</pre> <h2>SEE ALSO</h2>
<p><b>acpl</b>(1), <b>amk_ccc</b>(1), <b>amk_grf</b>(1), <b>dgmap</b>(1), <b>gmap</b>(1), <b>gmtst</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
