---
title: "function::kernel_string_n(3)"
name: "function-kernel_string_n"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-kernel_string_n/"
description: "function::kernel_string_n – Retrieves string of given length from kernel memory"
---

<p>function::kernel_string_n – Retrieves string of given length from kernel memory</p> <h2>SYNOPSIS</h2>
<pre><code>    kernel_string_n:string(addr:long,n:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The kernel address to retrieve the string from</p>
<p><i>n</i></p>
<p>The maximum length of the string (if not null terminated)</p> <h2>DESCRIPTION</h2>
<p>Returns the C string of a maximum given length from a given kernel memory address. Reports an error on string copy fault.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions</i>(3stap)</p>
