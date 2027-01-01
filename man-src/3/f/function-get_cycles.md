---
title: "function::get_cycles(3)"
name: "function-get_cycles"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-get_cycles/"
description: "function::get_cycles – Processor cycle count"
---

<p>function::get_cycles – Processor cycle count</p> <h2>SYNOPSIS</h2>
<pre><code>    get_cycles:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the processor cycle counter value if available, else it returns zero. The cycle counter is free running and unsynchronized on each processor. Thus, the order of events cannot determined by comparing the results of the get_cycles function on different processors.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::timestamp</i>(3stap)</p>
