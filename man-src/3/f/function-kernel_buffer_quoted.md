---
title: "function::kernel_buffer_quoted(3)"
name: "function-kernel_buffer_quoted"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-kernel_buffer_quoted/"
description: "function::kernel_buffer_quoted – Retrieves and quotes buffer from kernel space"
---

<p>function::kernel_buffer_quoted – Retrieves and quotes buffer from kernel space</p> <h2>SYNOPSIS</h2>
<pre><code>1) kernel_buffer_quoted:string(addr:long,inlen:long)
2) kernel_buffer_quoted:string(addr:long,inlen:long,outlen:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the kernel space address to retrieve the buffer from</p>
<p><i>inlen</i></p>
<p>the exact length of the buffer to read</p>
<p><i>outlen</i></p>
<p>the maximum length of the output string</p> <h2>DESCRIPTION</h2>
<p>1) Reads inlen characters of a buffer from the given kernel space memory address, and returns up to MAXSTRINGLEN characters, where any ASCII characters that are not printable are replaced by the corresponding escape sequence in the returned string. Note that the string will be surrounded by double quotes. On the rare cases when kernel space data is not accessible at the given address, the address itself is returned as a string, without double quotes.</p>
<p>2) Reads inlen characters of a buffer from the given kernel space memory address, and returns up to outlen characters, where any ASCII characters that are not printable are replaced by the corresponding escape sequence in the returned string. Note that the string will be surrounded by double quotes. On the rare cases when kernel space data is not accessible at the given address, the address itself is returned as a string, without double quotes.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions</i>(3stap)</p>
