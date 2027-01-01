---
title: "function::user_string_quoted(3)"
name: "function-user_string_quoted"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_string_quoted/"
description: "function::user_string_quoted – Retrieves and quotes string from user space"
---

<p>function::user_string_quoted – Retrieves and quotes string from user space</p> <h2>SYNOPSIS</h2>
<pre><code>    user_string_quoted:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the string from</p> <h2>DESCRIPTION</h2>
<p>Returns the null terminated C string from a given user space memory address where any ASCII characters that are not printable are replaced by the corresponding escape sequence in the returned string. Note that the string will be surrounded by double quotes. On the rare cases when userspace data is not accessible at the given address, the address itself is returned as a string, without double quotes.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
