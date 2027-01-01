---
title: "function::kernel_or_user_string_quoted(3)"
name: "function-kernel_or_user_string_quoted"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-kernel_or_user_string_quoted/"
description: "function::kernel_or_user_string_quoted – Retrieves and quotes string from kernel or user memory"
---

<p>function::kernel_or_user_string_quoted – Retrieves and quotes string from kernel or user memory</p> <h2>SYNOPSIS</h2>
<pre><code>    kernel_or_user_string_quoted:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the kernel or user memory address to retrieve the string from</p> <h2>DESCRIPTION</h2>
<p>Similar to kernel_string_quoted except user memory is a fallback method</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions</i>(3stap)</p>
