---
title: "function::set_user_string(3)"
name: "function-set_user_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-set_user_string/"
description: "function::set_user_string – Writes a string to user memory"
---

<p>function::set_user_string – Writes a string to user memory</p> <h2>SYNOPSIS</h2>
<pre><code>    set_user_string(addr:long,val:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The user address to write the string to</p>
<p><i>val</i></p>
<p>The string which is to be written</p> <h2>DESCRIPTION</h2>
<p>Writes the given string to a given user memory address. Reports an error when writing to the given address fails. Requires the use of guru mode (-g).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions-guru</i>(3stap)</p>
