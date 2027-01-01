---
title: "function::symname(3)"
name: "function-symname"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-symname/"
description: "function::symname – Return the kernel symbol associated with the given address"
---

<p>function::symname – Return the kernel symbol associated with the given address</p> <h2>SYNOPSIS</h2>
<pre><code>    symname:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The address to translate</p> <h2>DESCRIPTION</h2>
<p>Returns the (function) symbol name associated with the given address if known. If not known it will return the hex string representation of addr.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-symbols</i>(3stap)</p>
