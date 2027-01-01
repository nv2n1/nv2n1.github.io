---
title: "function::user_ushort(3)"
name: "function-user_ushort"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_ushort/"
description: "function::user_ushort – Retrieves an unsigned short value stored in user space"
---

<p>function::user_ushort – Retrieves an unsigned short value stored in user space</p> <h2>SYNOPSIS</h2>
<pre><code>    user_ushort:long(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the unsigned short from</p> <h2>DESCRIPTION</h2>
<p>Returns the unsigned short value from a given user space address. Returns zero when user space data is not accessible.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
