---
title: "function::modname(3)"
name: "function-modname"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-modname/"
description: "function::modname – Return the kernel module name loaded at the address"
---

<p>function::modname – Return the kernel module name loaded at the address</p> <h2>SYNOPSIS</h2>
<pre><code>    modname:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The address to map to a kernel module name</p> <h2>DESCRIPTION</h2>
<p>Returns the module name associated with the given address if known. If not known it will raise an error. If the address was not in a kernel module, but in the kernel itself, then the string “kernel” will be returned.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-symbols</i>(3stap)</p>
