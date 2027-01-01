---
title: "function::user_ushort_error(3)"
name: "function-user_ushort_error"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_ushort_error/"
description: "function::user_ushort_error – Retrieves an unsigned short value stored in user space"
---

<p>function::user_ushort_error – Retrieves an unsigned short value stored in user space</p> <h2>SYNOPSIS</h2>
<pre><code>    user_ushort_error:long(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the unsigned short from</p> <h2>DESCRIPTION</h2>
<p>Returns the unsigned short value from a given user space address. If the user space data is not accessible, an error will occur.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
