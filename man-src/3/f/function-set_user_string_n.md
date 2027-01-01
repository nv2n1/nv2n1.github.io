---
title: "function::set_user_string_n(3)"
name: "function-set_user_string_n"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-set_user_string_n/"
description: "function::set_user_string_n – Writes a string of given length to user memory"
---

<p>function::set_user_string_n – Writes a string of given length to user memory</p> <h2>SYNOPSIS</h2>
<pre><code>    set_user_string_n(addr:long,n:long,val:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The user address to write the string to</p>
<p><i>n</i></p>
<p>The maximum length of the string</p>
<p><i>val</i></p>
<p>The string which is to be written</p> <h2>DESCRIPTION</h2>
<p>Writes the given string up to a maximum given length to a given user memory address. Reports an error on string copy fault. Requires the use of guru mode (-g).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions-guru</i>(3stap)</p>
