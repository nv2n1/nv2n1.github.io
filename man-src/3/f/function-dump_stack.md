---
title: "function::dump_stack(3)"
name: "function-dump_stack"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-dump_stack/"
description: "function::dump_stack – Send the kernel backtrace to the kernel trace buffer"
---

<p>function::dump_stack – Send the kernel backtrace to the kernel trace buffer</p> <h2>SYNOPSIS</h2>
<pre><code>    dump_stack()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>Print the current kernel backtrace to the kernel trace buffer. not be safely called from all kernel probe contexts, so is restricted to guru mode only. Under the hood, it calls the kernel C API function dump_stack directly.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::logging</i>(3stap)</p>
