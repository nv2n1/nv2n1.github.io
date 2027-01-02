---
title: "fst-parse(1)"
name: "fst-parse"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fst-parse/"
description: "fst-parse – analyzes input with a pipeline of transducers"
---

<p>fst-parse – analyzes input with a pipeline of transducers</p> <h2>SYNOPSIS</h2>
<pre><code>fst-parse file1 [ file [ file ] ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-t file</b></dt> 
<dd>add the transducer stored in <i>file</i> at the end of the pipeline.</dd> 
<dt><b>-h</b></dt> 
<dd>print usage information.</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode</dd> 
<dt><b>-d</b></dt> 
<dd>debugging mode</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>fst-parse</i> must be used instead of <i>fst-infl</i> if several transducers have to be composed online in order to produce an analysis. Otherwise, <i>fst-parse</i> is identical to <i>fst-infl.</i> Option -t can be used multiply.</p>
 <h2>BUGS</h2>
<p>No bugs are known so far.</p> <h2>SEE ALSO</h2>
<p>fst-infl, fst-compiler</p> <h2>AUTHOR</h2>
<p>Helmut Schmid, Institute for Computational Linguistics, University of Stuttgart, Email: schmid@ims.uni-stuttgart.de, This software is available under the GNU Public License.</p>
