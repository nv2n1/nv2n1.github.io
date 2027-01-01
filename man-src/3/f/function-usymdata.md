---
title: "function::usymdata(3)"
name: "function-usymdata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-usymdata/"
description: "function::usymdata – Return the symbol and module offset of an address."
---

<p>function::usymdata – Return the symbol and module offset of an address.</p> <h2>SYNOPSIS</h2>
<pre><code>    usymdata:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The address to translate.</p> <h2>DESCRIPTION</h2>
<p>Returns the (function) symbol name associated with the given address in the current task if known, the offset from the start and the size of the symbol, plus the module name (between brackets). If symbol is unknown, but module is known, the offset inside the module, plus the size of the module is added. If any element is not known it will be omitted and if the symbol name is unknown it will return the hex string for the given address.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-symbols</i>(3stap)</p>
