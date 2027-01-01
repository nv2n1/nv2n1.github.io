---
title: "function::user_char_error(3)"
name: "function-user_char_error"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_char_error/"
description: "function::user_char_error – Retrieves a char value stored in user space"
---

<p>function::user_char_error – Retrieves a char value stored in user space</p> <h2>SYNOPSIS</h2>
<pre><code>    user_char_error:long(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the char from</p> <h2>DESCRIPTION</h2>
<p>Returns the char value from a given user space address. If the user space data is not accessible, an error will occur.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
