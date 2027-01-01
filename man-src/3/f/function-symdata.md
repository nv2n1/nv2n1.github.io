---
title: "function::symdata(3)"
name: "function-symdata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-symdata/"
description: "function::symdata – Return the kernel symbol and module offset for the address"
---

<p>function::symdata – Return the kernel symbol and module offset for the address</p> <h2>SYNOPSIS</h2>
<pre><code>    symdata:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The address to translate</p> <h2>DESCRIPTION</h2>
<p>Returns the (function) symbol name associated with the given address if known, the offset from the start and size of the symbol, plus module name (between brackets). If symbol is unknown, but module is known, the offset inside the module, plus the size of the module is added. If any element is not known it will be omitted and if the symbol name is unknown it will return the hex string for the given address.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-symbols</i>(3stap)</p>
