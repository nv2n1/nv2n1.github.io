---
title: "fst-lowmem(1)"
name: "fst-lowmem"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fst-lowmem/"
description: "fst-lowmem – transforms transducers to the lowmem format"
---

<p>fst-lowmem – transforms transducers to the lowmem format</p> <h2>SYNOPSIS</h2>
<pre><code>fst-lowmem [ file [ file ] ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>Switch surface and analysis layer of the transducer. You have to use this switch in order to use <i>fst-infl3</i> for generation rather than analysis.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>fst-lowmem</i> reads a transducer in standard format from the input and writes it in lowmem format to the output. The lowmem format is only support by the fst-infl3 program.</p>
 <h2>BUGS</h2>
<p>No bugs are known so far.</p> <h2>SEE ALSO</h2>
<p>fst-compiler, fst-infl3</p> <h2>AUTHOR</h2>
<p>Helmut Schmid, Institute for Computational Linguistics, University of Stuttgart, Email: schmid@ims.uni-stuttgart.de, This software is available under the GNU Public License.</p>
