---
title: "function::jiffies(3)"
name: "function-jiffies"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-jiffies/"
description: "function::jiffies – Kernel jiffies count"
---

<p>function::jiffies – Kernel jiffies count</p> <h2>SYNOPSIS</h2>
<pre><code>    jiffies:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the value of the kernel jiffies variable. This value is incremented periodically by timer interrupts, and may wrap around a 32-bit or 64-bit boundary. See <b>HZ</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::timestamp</i>(3stap)</p>
