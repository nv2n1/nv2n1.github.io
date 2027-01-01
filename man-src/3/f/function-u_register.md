---
title: "function::u_register(3)"
name: "function-u_register"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-u_register/"
description: "function::u_register – Return the unsigned value of the named CPU register"
---

<p>function::u_register – Return the unsigned value of the named CPU register</p> <h2>SYNOPSIS</h2>
<pre><code>    u_register:long(name:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>name</i></p>
<p>Name of the register to return</p> <h2>DESCRIPTION</h2>
<p>Same as register(name), except that if the register is 32 bits wide, it is zero-extended to 64 bits.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::registers</i>(3stap)</p>
