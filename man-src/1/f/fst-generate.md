---
title: "fst-generate(1)"
name: "fst-generate"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fst-generate/"
description: "fst-generate – randomly generate strings of character pairs from a transducer"
---

<p>fst-generate – randomly generate strings of character pairs from a transducer</p> <h2>SYNOPSIS</h2>
<pre><code>fst-generate file1 [ file [ file ] ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b></dt> 
<dd>print upper layer characters only</dd> 
<dt><b>-l</b></dt> 
<dd>print lower layer characters only</dd> 
<dt><b>-b</b></dt> 
<dd>print upper and lower layer characters as separate strings</dd> 
<dt><b>-h</b></dt> 
<dd>print usage information.</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>fst-generate</i> randomly generate sequences of character pairs which are accepted by the transducer.</p>
 <h2>BUGS</h2>
<p>No bugs are known so far.</p> <h2>SEE ALSO</h2>
<p>fst-parse</p> <h2>AUTHOR</h2>
<p>Helmut Schmid, Institute for Computational Linguistics, University of Stuttgart, Email: schmid@ims.uni-stuttgart.de, This software is available under the GNU Public License.</p>
