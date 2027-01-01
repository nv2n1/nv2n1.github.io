---
title: "Catmandu::Fix::Bind::benchmark(3)"
name: "catmandu-fix-bind-benchmark"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-benchmark/"
description: "Catmandu::Fix::Bind::benchmark – a binder that calculates the execution time of Fix functions"
---

<p>Catmandu::Fix::Bind::benchmark – a binder that calculates the execution time of Fix functions</p> <h2>SYNOPSIS</h2>
<pre><code> do benchmark(output:/dev/stderr)
    foo()
 end
 # will create as side effect computation statistics on the stderr
 elapsed   command              calls    sec/comm
 -------------------------------------------------------------
 0.000006  Catmandu::Fix::foo   1 times  0.000006 secs/command</code></pre><h2>DESCRIPTION</h2>
<p>The benchmark binder computes all the Fix function plus as side effect calculates the execution time of all wrapped functions over all input records.</p> <h2>CONFIGURATION</h2> <h3>output</h3>
<p>Required. The path of a file to which the benchmark statistics will be written.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p>
