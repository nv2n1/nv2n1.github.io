---
title: "function::symline(3)"
name: "function-symline"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-symline/"
description: "function::symline – Return the line number of an address."
---

<p>function::symline – Return the line number of an address.</p> <h2>SYNOPSIS</h2>
<pre><code>    symline:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The address to translate.</p> <h2>DESCRIPTION</h2>
<p>Returns the (approximate) line number of the given address, if known. If the line number cannot be found, the hex string representation of the address will be returned.</p>
