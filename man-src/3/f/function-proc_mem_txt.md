---
title: "function::proc_mem_txt(3)"
name: "function-proc_mem_txt"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-proc_mem_txt/"
description: "function::proc_mem_txt – Program text (code) size in pages"
---

<p>function::proc_mem_txt – Program text (code) size in pages</p> <h2>SYNOPSIS</h2>
<pre><code>1) proc_mem_txt:long()
2) proc_mem_txt:long(pid:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>pid</i></p>
<p>The pid of process to examine</p> <h2>DESCRIPTION</h2>
<p>1) Returns the current process text (code) size in pages, or zero when there is no current process or the number of pages couldn't be retrieved.</p>
<p>2) Returns the given process text (code) size in pages, or zero when the process doesn't exist or the number of pages couldn't be retrieved.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::proc_mem</i>(3stap)</p>
