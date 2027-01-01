---
title: "function::kernel_or_user_string_quoted_utf16(3)"
name: "function-kernel_or_user_string_quoted_utf16"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-kernel_or_user_string_quoted_utf16/"
description: "function::kernel_or_user_string_quoted_utf16 – Retrieves and quotes UTF-16 string from kernel or user memory"
---

<p>function::kernel_or_user_string_quoted_utf16 – Retrieves and quotes UTF-16 string from kernel or user memory</p> <h2>SYNOPSIS</h2>
<pre><code>    kernel_or_user_string_quoted_utf16:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the kernel or user memory address to retrieve the string from</p> <h2>DESCRIPTION</h2>
<p>Similar to kernel_string_quoted_utf16 except uses user memory as a fallback method</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions</i>(3stap)</p>
