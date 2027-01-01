---
title: "function::user_char(3)"
name: "function-user_char"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_char/"
description: "function::user_char – Retrieves a char value stored in user space"
---

<p>function::user_char – Retrieves a char value stored in user space</p> <h2>SYNOPSIS</h2>
<pre><code>    user_char:long(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the char from</p> <h2>DESCRIPTION</h2>
<p>Returns the char value from a given user space address. Returns zero when user space data is not accessible.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
