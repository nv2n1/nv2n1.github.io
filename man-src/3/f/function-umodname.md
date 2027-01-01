---
title: "function::umodname(3)"
name: "function-umodname"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-umodname/"
description: "function::umodname – Returns the (short) name of the user module."
---

<p>function::umodname – Returns the (short) name of the user module.</p> <h2>SYNOPSIS</h2>
<pre><code>    umodname:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>User-space address</p> <h2>DESCRIPTION</h2>
<p>Returns the short name of the user space module for the current task that that the given address is part of. Reports an error when the address isn't in a (mapped in) module, or the module cannot be found for some reason.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext</i>(3stap)</p>
