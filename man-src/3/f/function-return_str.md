---
title: "function::return_str(3)"
name: "function-return_str"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-return_str/"
description: "function::return_str – Formats the return value as a string"
---

<p>function::return_str – Formats the return value as a string</p> <h2>SYNOPSIS</h2>
<pre><code>    return_str:string(format:long,ret:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>format</i></p>
<p>Variable to determine return type base value</p>
<p><i>ret</i></p>
<p>Return value (typically <b>$return</b>)</p> <h2>DESCRIPTION</h2>
<p>This function is used by the syscall tapset, and returns a string. Set format equal to 1 for a decimal, 2 for hex, 3 for octal.</p>
<p>Note that this function is preferred over <b>returnstr</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::errno</i>(3stap)</p>
