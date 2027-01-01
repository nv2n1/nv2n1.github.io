---
title: "function::user_long_error(3)"
name: "function-user_long_error"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_long_error/"
description: "function::user_long_error – Retrieves a long value stored in user space"
---

<p>function::user_long_error – Retrieves a long value stored in user space</p> <h2>SYNOPSIS</h2>
<pre><code>    user_long_error:long(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the long from</p> <h2>DESCRIPTION</h2>
<p>Returns the long value from a given user space address. If the user space data is not accessible, an error will occur. Note that the size of the long depends on the architecture of the current user space task (for those architectures that support both 64/32 bit compat tasks).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
