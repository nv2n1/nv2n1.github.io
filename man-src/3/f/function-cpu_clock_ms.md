---
title: "function::cpu_clock_ms(3)"
name: "function-cpu_clock_ms"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-cpu_clock_ms/"
description: "function::cpu_clock_ms – Number of milliseconds on the given cpu's clock"
---

<p>function::cpu_clock_ms – Number of milliseconds on the given cpu's clock</p> <h2>SYNOPSIS</h2>
<pre><code>    cpu_clock_ms:long(cpu:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>cpu</i></p>
<p>Which processor's clock to read</p> <h2>DESCRIPTION</h2>
<p>This function returns the number of milliseconds on the given cpu's clock. This is always monotonic comparing on the same cpu, but may have some drift between cpus (within about a jiffy).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::timestamp_monotonic</i>(3stap)</p>
