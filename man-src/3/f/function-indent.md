---
title: "function::indent(3)"
name: "function-indent"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-indent/"
description: "function::indent – returns an amount of space to indent"
---

<p>function::indent – returns an amount of space to indent</p> <h2>SYNOPSIS</h2>
<pre><code>    indent:string(delta:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>delta</i></p>
<p>the amount of space added/removed for each call</p> <h2>DESCRIPTION</h2>
<p>This function returns a string with appropriate indentation. Call it with a small positive or matching negative delta. Unlike the thread_indent function, the indent does not track individual indent values on a per thread basis.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::indent</i>(3stap)</p>
