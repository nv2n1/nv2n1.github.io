---
title: "function::errno_str(3)"
name: "function-errno_str"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-errno_str/"
description: "function::errno_str – Symbolic string associated with error code"
---

<p>function::errno_str – Symbolic string associated with error code</p> <h2>SYNOPSIS</h2>
<pre><code>    errno_str:string(err:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>err</i></p>
<p>The error number received</p> <h2>DESCRIPTION</h2>
<p>This function returns the symbolic string associated with the giver error code, such as ENOENT for the number 2, or E#3333 for an out-of-range value such as 3333.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::errno</i>(3stap)</p>
