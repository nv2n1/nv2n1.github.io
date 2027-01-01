---
title: "function::ulong_arg(3)"
name: "function-ulong_arg"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ulong_arg/"
description: "function::ulong_arg – Return function argument as unsigned long"
---

<p>function::ulong_arg – Return function argument as unsigned long</p> <h2>SYNOPSIS</h2>
<pre><code>    ulong_arg:long(n:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>index of argument to return</p> <h2>DESCRIPTION</h2>
<p>Return the value of argument n as an unsigned long. On architectures where a long is 32 bits, the value is zero-extended to 64 bits.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::registers</i>(3stap)</p>
