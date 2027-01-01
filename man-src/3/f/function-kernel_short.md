---
title: "function::kernel_short(3)"
name: "function-kernel_short"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-kernel_short/"
description: "function::kernel_short – Retrieves a short value stored in kernel memory"
---

<p>function::kernel_short – Retrieves a short value stored in kernel memory</p> <h2>SYNOPSIS</h2>
<pre><code>    kernel_short:long(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The kernel address to retrieve the short from</p> <h2>DESCRIPTION</h2>
<p>Returns the short value from a given kernel memory address. Reports an error when reading from the given address fails.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions</i>(3stap)</p>
