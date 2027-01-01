---
title: "function::kernel_string_quoted(3)"
name: "function-kernel_string_quoted"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-kernel_string_quoted/"
description: "function::kernel_string_quoted – Retrieves and quotes string from kernel memory"
---

<p>function::kernel_string_quoted – Retrieves and quotes string from kernel memory</p> <h2>SYNOPSIS</h2>
<pre><code>    kernel_string_quoted:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the kernel memory address to retrieve the string from</p> <h2>DESCRIPTION</h2>
<p>Returns the null terminated C string from a given kernel memory address where any ASCII characters that are not printable are replaced by the corresponding escape sequence in the returned string. Note that the string will be surrounded by double quotes. If the kernel memory data is not accessible at the given address, the address itself is returned as a string, without double quotes.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions</i>(3stap)</p>
