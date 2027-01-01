---
title: "lat_ops(8)"
name: "lat_ops"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_ops/"
description: "lat_ops – basic CPU operation parallelism"
---

<p>lat_ops – basic CPU operation parallelism</p> <h2>SYNOPSIS</h2>
<pre><code>lat_ops [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_ops</b> measures the latency of basic CPU operations, such as integer ADD.</p>
<dl> 
<dt>integer bit, add, mul, div, mod operations</dt> 
<dd>maximum parallelism for integer XOR, ADD, MUL, DIV, MOD operations.</dd> 
<dt>uint64 bit, add, mul, div, mod operations</dt> 
<dd>maximum parallelism for uint64 XOR, ADD, MUL, DIV, MOD operations.</dd> 
<dt>float add, mul, div operations</dt> 
<dd>maximum parallelism for flot ADD, MUL, DIV operations.</dd> 
<dt>double add, mul, div operations</dt> 
<dd>maximum parallelism for flot ADD, MUL, DIV operations.</dd>
</dl> <h2>BUGS</h2>
<p>This benchmark is highly experimental and may sometimes (frequently?) give erroneous results.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), par_ops(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
