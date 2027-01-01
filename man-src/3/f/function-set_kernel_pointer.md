---
title: "function::set_kernel_pointer(3)"
name: "function-set_kernel_pointer"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-set_kernel_pointer/"
description: "function::set_kernel_pointer – Writes a pointer value to kernel memory."
---

<p>function::set_kernel_pointer – Writes a pointer value to kernel memory.</p> <h2>SYNOPSIS</h2>
<pre><code>    set_kernel_pointer(addr:long,val:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The kernel address to write the pointer to</p>
<p><i>val</i></p>
<p>The pointer which is to be written</p> <h2>DESCRIPTION</h2>
<p>Writes the pointer value to a given kernel memory address. Reports an error when writing to the given address fails. Requires the use of guru mode (-g).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions-guru</i>(3stap)</p>
