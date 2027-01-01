---
title: "function::user_string_nofault(3)"
name: "function-user_string_nofault"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_string_nofault/"
description: "function::user_string_nofault – Retrieves string from user space"
---

<p>function::user_string_nofault – Retrieves string from user space</p> <h2>SYNOPSIS</h2>
<pre><code>    user_string_nofault:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the string from</p> <h2>DESCRIPTION</h2>
<p>Returns the null terminated C string from a given user space memory address. Returns the empty string if userspace data is not accessible.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
