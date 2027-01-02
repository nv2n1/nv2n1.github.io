---
title: "fst-parse2(1)"
name: "fst-parse2"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fst-parse2/"
description: "fst-parse2 – analyses input with a pipeline of transducers"
---

<p>fst-parse2 – analyses input with a pipeline of transducers</p> <h2>SYNOPSIS</h2>
<pre><code>fst-parse2 file1 [ file [ file ] ]</code></pre><h2>OPTIONS</h2>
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
<p><i>fst-parse2</i> is similar to <i>fst-parse</i> but prints the transducer resulting from the composition of the input string with the argument transducer(s) instead of a sequence of analysis strings.</p>
 <h2>BUGS</h2>
<p>No bugs are known so far.</p> <h2>SEE ALSO</h2>
<p>fst-parse</p> <h2>AUTHOR</h2>
<p>Helmut Schmid, Institute for Computational Linguistics, University of Stuttgart, Email: schmid@ims.uni-stuttgart.de, This software is available under the GNU Public License.</p>
