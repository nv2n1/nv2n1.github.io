---
title: "function::set_kernel_string_n(3)"
name: "function-set_kernel_string_n"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-set_kernel_string_n/"
description: "function::set_kernel_string_n – Writes a string of given length to kernel memory"
---

<p>function::set_kernel_string_n – Writes a string of given length to kernel memory</p> <h2>SYNOPSIS</h2>
<pre><code>    set_kernel_string_n(addr:long,n:long,val:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The kernel address to write the string to</p>
<p><i>n</i></p>
<p>The maximum length of the string</p>
<p><i>val</i></p>
<p>The string which is to be written</p> <h2>DESCRIPTION</h2>
<p>Writes the given string up to a maximum given length to a given kernel memory address. Reports an error on string copy fault. Requires the use of guru mode (-g).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions-guru</i>(3stap)</p>
