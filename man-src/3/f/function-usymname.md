---
title: "function::usymname(3)"
name: "function-usymname"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-usymname/"
description: "function::usymname – Return the symbol of an address in the current task."
---

<p>function::usymname – Return the symbol of an address in the current task.</p> <h2>SYNOPSIS</h2>
<pre><code>    usymname:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The address to translate.</p> <h2>DESCRIPTION</h2>
<p>Returns the (function) symbol name associated with the given address if known. If not known it will return the hex string representation of addr.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-symbols</i>(3stap)</p>
