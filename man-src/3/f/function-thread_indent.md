---
title: "function::thread_indent(3)"
name: "function-thread_indent"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-thread_indent/"
description: "function::thread_indent – returns an amount of space with the current task information"
---

<p>function::thread_indent – returns an amount of space with the current task information</p> <h2>SYNOPSIS</h2>
<pre><code>    thread_indent:string(delta:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>delta</i></p>
<p>the amount of space added/removed for each call</p> <h2>DESCRIPTION</h2>
<p>This function returns a string with appropriate indentation for a thread. Call it with a small positive or matching negative delta. If this is the real outermost, initial level of indentation, then the function resets the relative timestamp base to zero. The timestamp is as per provided by the __indent_timestamp function, which by default measures microseconds.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::indent</i>(3stap)</p>
