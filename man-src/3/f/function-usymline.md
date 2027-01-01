---
title: "function::usymline(3)"
name: "function-usymline"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-usymline/"
description: "function::usymline – Return the line number of an address."
---

<p>function::usymline – Return the line number of an address.</p> <h2>SYNOPSIS</h2>
<pre><code>    usymline:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The address to translate.</p> <h2>DESCRIPTION</h2>
<p>Returns the (approximate) line number of the given address, if known. If the line number cannot be found, the hex string representation of the address will be returned.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-symbols</i>(3stap)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ucontext-symbols</i>(3stap)</p>
