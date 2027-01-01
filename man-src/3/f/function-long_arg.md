---
title: "function::long_arg(3)"
name: "function-long_arg"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-long_arg/"
description: "function::long_arg – Return function argument as signed long"
---

<p>function::long_arg – Return function argument as signed long</p> <h2>SYNOPSIS</h2>
<pre><code>    long_arg:long(n:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>index of argument to return</p> <h2>DESCRIPTION</h2>
<p>Return the value of argument n as a signed long. On architectures where a long is 32 bits, the value is sign-extended to 64 bits.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::registers</i>(3stap)</p>
