---
title: "fst-text2bin(1)"
name: "fst-text2bin"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fst-text2bin/"
description: "fst-text2bin – converts a transducer from its text form to binary format"
---

<p>fst-text2bin – converts a transducer from its text form to binary format</p> <h2>SYNOPSIS</h2>
<pre><code>fst-text2bin text-file bin-file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print usage information.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>fst-text2bin</b> is a tool which reads a transducer which was stored in text form from the input file and write it in the binary format to the output file. The input format is identical to the output format of the <i>fst-print</i> command. The output format is equivalent to the standard output format of the <i>fst-compiler</i> program. The programs <i>fst-compact</i> and <i>fst-lowmem</i> can be used to produce the other binary transducer formats.</p>
 <h2>BUGS</h2>
<p>No bugs are known so far.</p> <h2>SEE ALSO</h2>
<p>fst-compiler, fst-print, fst-compact, fst-lowmem</p> <h2>AUTHOR</h2>
<p>Helmut Schmid, Institute for Computational Linguistics, University of Stuttgart, Email: schmid@ims.uni-stuttgart.de, This software is available under the GNU Public License.</p>
