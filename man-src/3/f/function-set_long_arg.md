---
title: "function::set_long_arg(3)"
name: "function-set_long_arg"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-set_long_arg/"
description: "function::set_long_arg – Set argument as signed long"
---

<p>function::set_long_arg – Set argument as signed long</p> <h2>SYNOPSIS</h2>
<pre><code>    set_long_arg(n:long,v:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>index of argument to set</p>
<p><i>v</i></p>
<p>value to set</p> <h2>DESCRIPTION</h2>
<p>Set the value of argument n as a signed long. On architectures where a long is 32 bits, the value is sign-extended to 64 bits.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::registers</i>(3stap)</p>
