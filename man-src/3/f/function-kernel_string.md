---
title: "function::kernel_string(3)"
name: "function-kernel_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-kernel_string/"
description: "function::kernel_string – Retrieves string from kernel memory"
---

<p>function::kernel_string – Retrieves string from kernel memory</p> <h2>SYNOPSIS</h2>
<pre><code>1) kernel_string:string(addr:long)
2) kernel_string:string(addr:long,err_msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The kernel address to retrieve the string from</p>
<p><i>err_msg</i></p>
<p>The error message to return when data isn't available</p> <h2>DESCRIPTION</h2>
<p>1) This function returns the null terminated C string from a given kernel memory address. Reports an error on string copy fault.</p>
<p>2) This function returns the null terminated C string from a given kernel memory address. Reports the given error message on string copy fault.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions</i>(3stap)</p>
