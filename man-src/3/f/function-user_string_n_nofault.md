---
title: "function::user_string_n_nofault(3)"
name: "function-user_string_n_nofault"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_string_n_nofault/"
description: "function::user_string_n_nofault – Retrieves string of given length from user space"
---

<p>function::user_string_n_nofault – Retrieves string of given length from user space</p> <h2>SYNOPSIS</h2>
<pre><code>    user_string_n_nofault(addr:long,n:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the string from</p>
<p><i>n</i></p>
<p>the maximum length of the string (if not null terminated)</p> <h2>DESCRIPTION</h2>
<p>Returns the C string of a maximum given length from a given user space address. Returns the empty string when userspace data is not accessible at the given address.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
