---
title: "function::user_string_n(3)"
name: "function-user_string_n"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_string_n/"
description: "function::user_string_n – Retrieves string of given length from user space"
---

<p>function::user_string_n – Retrieves string of given length from user space</p> <h2>SYNOPSIS</h2>
<pre><code>1) user_string_n:string(addr:long,n:long)
2) user_string_n:string(addr:long,n:long,err_msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the string from</p>
<p><i>n</i></p>
<p>the maximum length of the string (if not null terminated)</p>
<p><i>err_msg</i></p>
<p>the error message to return when data isn't available</p> <h2>DESCRIPTION</h2>
<p>1) Returns the C string of a maximum given length from a given user space address. Reports an error on the rare cases when userspace data is not accessible at the given address.</p>
<p>2) Returns the C string of a maximum given length from a given user space address. Returns the given error message string on the rare cases when userspace data is not accessible at the given address.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
