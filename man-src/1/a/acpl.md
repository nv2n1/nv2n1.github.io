---
title: "acpl(1)"
name: "acpl"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acpl/"
description: "acpl – compile a target architectures"
---

<p><b>acpl </b>- compile a target architectures <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>acpl [options] [itfile] [otfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>acpl</b> program compiles a decomposition-defined target architecture file <i>itfile</i> of type '<b>deco</b> 0' into a compiled decomposition-defined target architecture of type '<b>deco</b> 1', stored in file <i>otfile</i>.</p>
<p>Compiling a decomposition-defined architecture amounts to computing the distance matrix of all possible subdomains, from the distance matrix of all terminal subdomains provided in the '<b>deco</b> 0' format. Since this computation is internally performed every time a '<b>deco</b> 0' format is read, and is quadratic in time, pre-compiling the target architecture by means of <b>acpl</b> can save some time when repeatedly computing mappings on a large decomposition-defined '<b>deco</b> 0' target architecture.</p>
<p>When the proper libraries have been included at compile time, <b>acpl</b> can directly handle compressed files, both as input and output. A stream is treated as compressed whenever its name is postfixed with a compressed file extension, such as in 'brol.tgt.bz2' or '-.gz'. The compression formats which can be supported are the bzip2 format ('.bz2'), the gzip format ('.gz'), and the lzma format ('.lzma').</p>
<p>Since decomposition-defined target architecture files have a size which is quadratic in the number of target vertices, because of the distance matrix structures, using compressed files to store them may save a lot of space, especially for compiled target architecture files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Create a compiled cube-connected-cycle target architecture of dimension 4, and save it under the <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) format to file 'ccc4c.tgt.gz'. The dash '-' standard file name is used so that the '<b>deco</b> 0' target architecture description produced by <b>amk_ccc</b>(1) is read from the standard input, through the pipe.</p>

<pre>    $ amk_ccc 4 | acpl - ccc4c.tgt.gz
</pre> <h2>SEE ALSO</h2>
<p><b>amk_grf</b>(1), <b>amk_ccc</b>(1), <b>atst</b>(1), <b>dgmap</b>(1), <b>gmap</b>(1), <b>gmtst</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
