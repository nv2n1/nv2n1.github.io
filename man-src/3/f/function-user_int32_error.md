---
title: "function::user_int32_error(3)"
name: "function-user_int32_error"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_int32_error/"
description: "function::user_int32_error – Retrieves a 32-bit integer value stored in user space"
---

<p>function::user_int32_error – Retrieves a 32-bit integer value stored in user space</p> <h2>SYNOPSIS</h2>
<pre><code>    user_int32_error:long(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the 32-bit integer from</p> <h2>DESCRIPTION</h2>
<p>Returns the 32-bit integer value from a given user space address. If the user space data is not accessible, an error will occur.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
