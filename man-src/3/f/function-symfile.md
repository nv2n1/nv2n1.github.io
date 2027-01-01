---
title: "function::symfile(3)"
name: "function-symfile"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-symfile/"
description: "function::symfile – Return the file name of a given address."
---

<p>function::symfile – Return the file name of a given address.</p> <h2>SYNOPSIS</h2>
<pre><code>    symfile:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The address to translate.</p> <h2>DESCRIPTION</h2>
<p>Returns the file name of the given address, if known. If the file name cannot be found, the hex string representation of the address will be returned.</p>
