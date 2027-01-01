---
title: "function::registers_valid(3)"
name: "function-registers_valid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-registers_valid/"
description: "function::registers_valid – Determines validity of register and u_register in current context"
---

<p>function::registers_valid – Determines validity of <b>register</b> and <b>u_register</b> in current context</p> <h2>SYNOPSIS</h2>
<pre><code>    registers_valid:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns 1 if <b>register</b> and <b>u_register</b> can be used in the current context, or 0 otherwise. For example, <b>registers_valid</b> returns 0 when called from a begin or end probe.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
