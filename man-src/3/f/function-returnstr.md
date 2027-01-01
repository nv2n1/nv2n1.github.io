---
title: "function::returnstr(3)"
name: "function-returnstr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-returnstr/"
description: "function::returnstr – Formats the return value as a string"
---

<p>function::returnstr – Formats the return value as a string</p> <h2>SYNOPSIS</h2>
<pre><code>    returnstr:string(format:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>format</i></p>
<p>Variable to determine return type base value</p> <h2>DESCRIPTION</h2>
<p>This function is used by the nd_syscall tapset, and returns a string. Set format equal to 1 for a decimal, 2 for hex, 3 for octal.</p>
<p>Note that this function should only be used in dwarfless probes (i.e. 'kprobe.function(“foo”)'). Other probes should use <b>return_str</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::errno</i>(3stap)</p>
