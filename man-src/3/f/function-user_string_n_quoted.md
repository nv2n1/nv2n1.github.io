---
title: "function::user_string_n_quoted(3)"
name: "function-user_string_n_quoted"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_string_n_quoted/"
description: "function::user_string_n_quoted – Retrieves and quotes string from user space"
---

<p>function::user_string_n_quoted – Retrieves and quotes string from user space</p> <h2>SYNOPSIS</h2>
<pre><code>1) user_string_n_quoted:string(addr:long,n:long)
2) user_string_n_quoted:string(addr:long,inlen:long,outlen:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the string from</p>
<p><i>n</i></p>
<p>the maximum length of the string (if not null terminated)</p>
<p><i>inlen</i></p>
<p>the maximum length of the string to read (if not null terminated)</p>
<p><i>outlen</i></p>
<p>the maximum length of the output string</p> <h2>DESCRIPTION</h2>
<p>1) Returns up to n characters of a C string from the given user space memory address where any ASCII characters that are not printable are replaced by the corresponding escape sequence in the returned string. Note that the string will be surrounded by double quotes. On the rare cases when userspace data is not accessible at the given address, the address itself is returned as a string, without double quotes.</p>
<p>2) Reads up to inlen characters of a C string from the given user space memory address, and returns up to outlen characters, where any ASCII characters that are not printable are replaced by the corresponding escape sequence in the returned string. Note that the string will be surrounded by double quotes. On the rare cases when userspace data is not accessible at the given address, the address itself is returned as a string, without double quotes.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
