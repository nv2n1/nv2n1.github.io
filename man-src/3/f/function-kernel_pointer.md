---
title: "function::kernel_pointer(3)"
name: "function-kernel_pointer"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-kernel_pointer/"
description: "function::kernel_pointer – Retrieves a pointer value stored in kernel memory"
---

<p>function::kernel_pointer – Retrieves a pointer value stored in kernel memory</p> <h2>SYNOPSIS</h2>
<pre><code>    kernel_pointer:long(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The kernel address to retrieve the pointer from</p> <h2>DESCRIPTION</h2>
<p>Returns the pointer value from a given kernel memory address. Reports an error when reading from the given address fails.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions</i>(3stap)</p>
