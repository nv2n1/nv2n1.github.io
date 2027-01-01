---
title: "function::addr(3)"
name: "function-addr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-addr/"
description: "function::addr – Address of the current probe point."
---

<p>function::addr – Address of the current probe point.</p> <h2>SYNOPSIS</h2>
<pre><code>    addr:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>Returns the instruction pointer from the current probe's register state. Not all probe types have registers though, in which case zero is returned. The returned address is suitable for use with functions like <b>symname</b> and <b>symdata</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
