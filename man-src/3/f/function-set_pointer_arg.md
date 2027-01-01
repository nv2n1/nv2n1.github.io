---
title: "function::set_pointer_arg(3)"
name: "function-set_pointer_arg"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-set_pointer_arg/"
description: "function::set_pointer_arg – Set function argument as pointer value"
---

<p>function::set_pointer_arg – Set function argument as pointer value</p> <h2>SYNOPSIS</h2>
<pre><code>    set_pointer_arg(n:long,v:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>n</i></p>
<p>index of argument to return</p>
<p><i>v</i></p>
<p>value to set</p> <h2>DESCRIPTION</h2>
<p>Set the unsigned value of argument n, same as ulong_arg. Can be used with any type of pointer.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::registers</i>(3stap)</p>
