---
title: "function::proc_mem_string(3)"
name: "function-proc_mem_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-proc_mem_string/"
description: "function::proc_mem_string – Human readable string of process memory usage"
---

<p>function::proc_mem_string – Human readable string of process memory usage</p> <h2>SYNOPSIS</h2>
<pre><code>1) proc_mem_string:string()
2) proc_mem_string:string(pid:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>pid</i></p>
<p>The pid of process to examine</p> <h2>DESCRIPTION</h2>
<p>1) Returns a human readable string showing the size, rss, shr, txt and data of the memory used by the current process. For example“size: 301m, rss: 11m, shr: 8m, txt: 52k, data: 2248k”.</p>
<p>2) Returns a human readable string showing the size, rss, shr, txt and data of the memory used by the given process. For example“size: 301m, rss: 11m, shr: 8m, txt: 52k, data: 2248k”.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::proc_mem</i>(3stap)</p>
