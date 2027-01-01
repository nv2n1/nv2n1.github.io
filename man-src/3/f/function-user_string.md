---
title: "function::user_string(3)"
name: "function-user_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_string/"
description: "function::user_string – Retrieves string from user space"
---

<p>function::user_string – Retrieves string from user space</p> <h2>SYNOPSIS</h2>
<pre><code>1) user_string:string(addr:long)
2) user_string:string(addr:long,err_msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the string from</p>
<p><i>err_msg</i></p>
<p>the error message to return when data isn't available</p> <h2>DESCRIPTION</h2>
<p>1) Returns the null terminated C string from a given user space memory address. Reports an error on the rare cases when userspace data is not accessible.</p>
<p>2) Returns the null terminated C string from a given user space memory address. Reports the given error message on the rare cases when userspace data is not accessible.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
