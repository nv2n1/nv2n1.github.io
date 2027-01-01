---
title: "function::indent_depth(3)"
name: "function-indent_depth"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-indent_depth/"
description: "function::indent_depth – returns the global nested-depth"
---

<p>function::indent_depth – returns the global nested-depth</p> <h2>SYNOPSIS</h2>
<pre><code>    indent_depth:long(delta:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>delta</i></p>
<p>the amount of depth added/removed for each call</p> <h2>DESCRIPTION</h2>
<p>This function returns a number for appropriate indentation, similar to <b>indent</b>. Call it with a small positive or matching negative delta. Unlike the thread_indent_depth function, the indent does not track individual indent values on a per thread basis.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::indent</i>(3stap)</p>
