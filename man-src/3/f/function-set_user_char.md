---
title: "function::set_user_char(3)"
name: "function-set_user_char"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-set_user_char/"
description: "function::set_user_char – Writes a char value to user memory"
---

<p>function::set_user_char – Writes a char value to user memory</p> <h2>SYNOPSIS</h2>
<pre><code>    set_user_char(addr:long,val:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The user address to write the char to</p>
<p><i>val</i></p>
<p>The char which is to be written</p> <h2>DESCRIPTION</h2>
<p>Writes the char value to a given user memory address. Reports an error when writing to the given address fails. Requires the use of guru mode (-g).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions-guru</i>(3stap)</p>
