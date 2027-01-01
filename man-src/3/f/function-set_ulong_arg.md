---
title: "function::set_ulong_arg(3)"
name: "function-set_ulong_arg"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-set_ulong_arg/"
description: "function::set_ulong_arg – Set function argument as unsigned long"
---

<p>function::set_ulong_arg – Set function argument as unsigned long</p> <h2>SYNOPSIS</h2>
<pre><code>    set_ulong_arg(n:long,v:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>index of argument to return</p>
<p><i>v</i></p>
<p>value to set</p> <h2>DESCRIPTION</h2>
<p>Set the value of argument n as an unsigned long. On architectures where a long is 32 bits, the value is zero-extended to 64 bits.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::registers</i>(3stap)</p>
